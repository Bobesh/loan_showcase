import asyncio
import json
import logging

import aiohttp
from aiokafka import AIOKafkaConsumer

from config import config
from db import get_db_connection, insert_application, insert_incomes
from enrichment import enrich_application
from models import EnrichedLoanApplication, LoanApplication
from validation import validate_application

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

logger = logging.getLogger(__name__)

NOTIFICATION_URL = config.notification_service_url
SCORING_URL = config.scoring_service_url

async def notify_rejected(app_id: int, reason: str):
    async with aiohttp.ClientSession() as session:
        await session.post(NOTIFICATION_URL, json={"id": app_id, "reason": reason})

async def call_scoring(app: EnrichedLoanApplication):
    async with aiohttp.ClientSession() as session:
        await session.post(SCORING_URL, json=app.model_dump(mode="json"))

async def process_message(msg):
    try:
        logger.info(f"Received message: {msg}")
        data = json.loads(msg.value)
        app = LoanApplication(**data)
    except Exception as e:
        logger.error(f"Invalid message format: {e}")
        return  # DLQ push would go here in real case

    conn = await get_db_connection()
    try:
        enriched = await enrich_application(app)
        valid, reason = validate_application(enriched)

        if not valid:
            logger.info(f"Rejected application: {msg}. Reason: {reason}")
            app_id = await insert_application(conn, enriched, "REJECTED")
            await notify_rejected(app_id, reason)
        else:
            logger.info(f"Accepted application: {msg}")
            app_id = await insert_application(conn, enriched, "PENDING_REVIEW")
            await insert_incomes(conn, app_id, enriched)
            await call_scoring(enriched)

    except Exception as e:
        logger.error(f"Processing error: {e}")
    finally:
        logger.info(f"Processed message: {msg}")
        await conn.close()

async def consume():
    consumer = AIOKafkaConsumer(
        "loan-requests",
        bootstrap_servers=config.kafka_bootstrap_servers,
        group_id="loan-processor"
    )
    await consumer.start()
    try:
        async for msg in consumer:
            await process_message(msg)
    finally:
        await consumer.stop()

if __name__ == "__main__":
    asyncio.run(consume())
