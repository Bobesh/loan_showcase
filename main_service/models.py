from datetime import datetime
from typing import List

from pydantic import BaseModel


class LoanApplication(BaseModel):
    first_name: str
    last_name: str
    email: str
    loan_eur: float
    due_time: datetime
    purpose: str
    created_at: datetime

class Income(BaseModel):
    year: int
    income_eur: float

class EnrichedLoanApplication(LoanApplication):
    credit: int
    incomes: List[Income]
    former_prisoner: bool
