import asyncio

import aiohttp

from config import config
from models import EnrichedLoanApplication, Income, LoanApplication

ENRICHMENT_SERVICES = {
    "credit": config.credit_enrichment_url,
    "income": config.income_enrichment_url,
    "customer": config.customer_enrichment_url,
}

async def enrich_application(app: LoanApplication) -> EnrichedLoanApplication:
    """Call all enrichment services in parallel and return EnrichedLoanApplication"""
    async with aiohttp.ClientSession() as session:
        async def call_service(url: str):
            async with session.post(url, json=app.model_dump(mode="json")) as resp:
                return await resp.json()

        credit_data, income_data, customer_data = await asyncio.gather(
            call_service(ENRICHMENT_SERVICES["credit"]),
            call_service(ENRICHMENT_SERVICES["income"]),
            call_service(ENRICHMENT_SERVICES["customer"]),
        )

    incomes = [Income(year=int(y.replace("_EUR", "")), income_eur=v)
               for y, v in income_data.items()]

    return EnrichedLoanApplication(
        **app.model_dump(),
        credit=credit_data["credit"],
        incomes=incomes,
        former_prisoner=customer_data["former_prisoner"]
    )
