from typing import Optional, Annotated
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field, ConfigDict, StringConstraints

# ---------- User Schemas ----------

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserRead(BaseModel):
    id: int
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)  # Pydantic v2 replacement for orm_mode

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserWithToken(UserRead):
    access_token: str
    token_type: str = "bearer"

# ---------- Budget Schemas ----------

MonthStr = Annotated[str, StringConstraints(pattern=r"^\d{4}-\d{2}$")]  # e.g., "2025-09"
Money = Annotated[Decimal, Field(ge=0, max_digits=14, decimal_places=2)]

class BudgetCreate(BaseModel):
    month: MonthStr
    income: Money

class BudgetRead(BaseModel):
    id: int
    user_id: int
    month: MonthStr
    income: Money
    needs: Money
    wants: Money
    savings: Money

    model_config = ConfigDict(from_attributes=True)

class BudgetUpdate(BaseModel):
    needs: Optional[Money] = None
    wants: Optional[Money] = None
    savings: Optional[Money] = None

# ---------- Transaction Schemas ----------


# Transaction input
class TransactionCreate(BaseModel):
    description: str
    amount: float
    category: Optional[str] = None
    transaction_date: Optional[date] = Field(None, alias="date")  # alias for model field

# Transaction output
class TransactionRead(BaseModel):
    id: int
    user_id: int
    description: str
    amount: float
    category: Optional[str]
    transaction_date: date = Field(..., alias="date")  # map model 'date' → schema 'transaction_date'

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)