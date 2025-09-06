# app/routers/budget.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas import BudgetCreate, BudgetRead, BudgetUpdate
from app.crud import create_budget, get_budgets, get_budget_by_month
from app.database import SessionLocal
from app.auth import get_current_user  # JWT dependency
from app.models import Budget  # Import model

router = APIRouter(prefix="/budgets", tags=["Budgets"])

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- CREATE ----------------
@router.post("/", response_model=BudgetRead)
def add_budget(
    budget_data: BudgetCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    existing = get_budget_by_month(db, current_user.id, budget_data.month)
    if existing:
        raise HTTPException(status_code=400, detail="Budget for this month already exists")
    return create_budget(db, current_user.id, budget_data)


# ---------------- READ ----------------
@router.get("/", response_model=List[BudgetRead])
def read_budgets(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_budgets(db, current_user.id)


@router.get("/{month}", response_model=BudgetRead)
def read_budget(
    month: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    budget = get_budget_by_month(db, current_user.id, month)
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")
    return budget


# ---------------- UPDATE ----------------
@router.put("/{month}", response_model=BudgetRead)
def update_budget(
    month: str,
    budget_data: BudgetUpdate,  # <-- use BudgetUpdate so income not required
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    budget = get_budget_by_month(db, current_user.id, month)
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    # Only update fields if provided
    needs = budget_data.needs if budget_data.needs is not None else budget.needs
    wants = budget_data.wants if budget_data.wants is not None else budget.wants
    savings = budget_data.savings if budget_data.savings is not None else budget.savings

    total = needs + wants + savings
    if total > budget.income:
        raise HTTPException(
            status_code=400,
            detail=f"Total of needs + wants + savings ({total}) exceeds income ({budget.income})"
        )

    budget.needs = needs
    budget.wants = wants
    budget.savings = savings

    db.commit()
    db.refresh(budget)
    return budget


# ---------------- DELETE ----------------
@router.delete("/{month}")
def delete_budget(
    month: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    budget = get_budget_by_month(db, current_user.id, month)
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    db.delete(budget)
    db.commit()
    return {"message": "Budget deleted successfully"}
