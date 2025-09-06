# app/routers/transactions.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
import os
import joblib

from app.database import SessionLocal
from app.models import Transaction, Budget
from app.schemas import TransactionCreate, TransactionRead
from app.auth import get_current_user
from app.summary import summarize_transactions  # Import the logic from summary.py

router = APIRouter(prefix="/transactions", tags=["Transactions"])

# --- Load ML model and TF-IDF vectorizer ---
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../ml_models/transaction_clf.joblib")
VECTORIZER_PATH = os.path.join(os.path.dirname(__file__), "../ml_models/tfidf_vectorizer.joblib")

clf: Optional[joblib.load] = None
vectorizer: Optional[joblib.load] = None

if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    clf = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

# --- Dependency to get DB session ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- Add a new transaction ---
@router.post("/", response_model=TransactionRead)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    category = transaction.category
    if not category and clf and vectorizer:
        X_vect = vectorizer.transform([transaction.description])
        category = clf.predict(X_vect)[0]

    new_transaction = Transaction(
        user_id=current_user.id,
        description=transaction.description,
        amount=transaction.amount,
        category=category or "Uncategorized",
        date=transaction.transaction_date or date.today()
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    return new_transaction


# --- Get all transactions for logged-in user ---
@router.get("/", response_model=List[TransactionRead])
def get_transactions(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    transactions = db.query(Transaction).filter(Transaction.user_id == current_user.id).all()
    return transactions


# --- Edit a transaction ---
@router.put("/{transaction_id}", response_model=TransactionRead)
def update_transaction(
    transaction_id: int,
    updated_transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id,
        Transaction.user_id == current_user.id
    ).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    # Update fields
    transaction.description = updated_transaction.description
    transaction.amount = updated_transaction.amount
    transaction.date = updated_transaction.transaction_date or transaction.date

    # Re-classify if category not provided
    if updated_transaction.category:
        transaction.category = updated_transaction.category
    elif clf and vectorizer:
        X_vect = vectorizer.transform([updated_transaction.description])
        transaction.category = clf.predict(X_vect)[0]

    db.commit()
    db.refresh(transaction)
    return transaction


# --- Delete a transaction ---
@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id,
        Transaction.user_id == current_user.id
    ).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    db.delete(transaction)
    db.commit()
    return {"message": "Transaction deleted successfully"}


# --- Get monthly budget summary with ML mapping ---
@router.get("/summary/{month}")
def get_budget_summary(
    month: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """
    month: "YYYY-MM" e.g., "2025-09"
    Returns:
        - budget: user's needs/wants/savings
        - spending: mapped spending in needs/wants/savings
        - spending_ml: actual ML categories (13 categories)
        - alerts: exceeded budget notifications
    """
    # Fetch user's budget for the month
    budget = db.query(Budget).filter(
        Budget.user_id == current_user.id,
        Budget.month == month
    ).first()

    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found for this month")

    # Fetch all transactions in that month
    transactions = db.query(Transaction).filter(
        Transaction.user_id == current_user.id,
        Transaction.date.like(f"{month}-%")
    ).all()

    # Summarize transactions using summary.py logic
    summary = summarize_transactions(transactions, budget)

    return summary
