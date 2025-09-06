from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import user, auth, budget, transactions
from app.database import engine
from app.models import Base

# Create all tables in the database
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="Smart Finance Tracker")

# ---------------- CORS Middleware ----------------
# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- Include Routers ----------------
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(budget.router)
app.include_router(transactions.router)

# ---------------- Root Endpoint ----------------
@app.get("/")
def root():
    return {"message": "Backend is working!"}
