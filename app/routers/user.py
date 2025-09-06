from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.schemas import UserCreate, UserRead
from app.crud import create_user, get_user_by_email, get_user_by_id
from app.database import SessionLocal
from app.auth import get_current_user
from app.utils import get_password_hash  # <-- utility for hashing

router = APIRouter(prefix="/users", tags=["Users"])


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- REGISTER ----------------
@router.post("/", response_model=UserRead)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return create_user(db, user.email, user.password)


# ---------------- GET CURRENT USER ----------------
@router.get("/me", response_model=UserRead)
def read_current_user(current_user=Depends(get_current_user)):
    return current_user


# ---------------- UPDATE PASSWORD ----------------
class PasswordUpdate(BaseModel):
    password: str

@router.put("/update-password")
def update_password(
    password_data: PasswordUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    user = get_user_by_id(db, current_user.id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.password_hash = get_password_hash(password_data.password)
    db.commit()
    return {"message": "Password updated successfully"}
