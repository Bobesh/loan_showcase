import asyncpg

from config import config
from models import EnrichedLoanApplication


async def get_db_connection():
    return await asyncpg.connect(
        user=config.postgres_user,
        password=config.postgres_password,
        database=config.postgres_db,
        host=config.postgres_host
    )

async def insert_application(conn, app: EnrichedLoanApplication, status: str) -> int:
    query = """INSERT INTO loan_applications
               (first_name, last_name, email, loan_eur, due_time, purpose,
                former_prisoner, credit, created_at, status)
               VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10)
               RETURNING id"""
    id = await conn.fetchval(
        query,
        app.first_name, app.last_name, app.email, app.loan_eur,
        app.due_time, app.purpose, app.former_prisoner, app.credit,
        app.created_at, status
    )
    return int(id)

async def insert_incomes(conn, application_id: int,
                         app: EnrichedLoanApplication) -> None:
    for income in app.incomes:
        await conn.execute(
            "INSERT INTO loan_incomes (application_id, year, income_eur)"
            " VALUES ($1,$2,$3)",
            application_id, income.year, income.income_eur
        )
