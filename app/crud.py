# app/crud.py
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from typing import List, Optional
from .models import User, Budget
from .schemas import BudgetCreate

# ----------------------
# Password Utilities
# ----------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# ----------------------
# User CRUD
# ----------------------
def create_user(db: Session, email: str, password: str) -> User:
    hashed_password = get_password_hash(password)
    user = User(email=email, password_hash=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

# ----------------------
# Budget CRUD
# ----------------------

# Create budget using 50/30/20 if user didn't provide breakdown
def create_budget(db: Session, user_id: int, budget_data: BudgetCreate):
    income = float(budget_data.income)
    needs = round(income * 0.5, 2)
    wants = round(income * 0.3, 2)
    savings = round(income * 0.2, 2)

    budget = Budget(
        user_id=user_id,
        month=budget_data.month,
        income=income,
        needs=needs,
        wants=wants,
        savings=savings
    )
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return budget

# Get all budgets for a user
def get_budgets(db: Session, user_id: int):
    return db.query(Budget).filter(Budget.user_id == user_id).all()

# Get budget by month
def get_budget_by_month(db: Session, user_id: int, month: str):
    return db.query(Budget).filter(Budget.user_id == user_id, Budget.month == month).first()
