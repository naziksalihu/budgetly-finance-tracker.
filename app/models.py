from sqlalchemy import Column, Integer, String, Date, Numeric, Text, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    # Relationships
    transactions = relationship("Transaction", back_populates="user")
    budgets = relationship("Budget", back_populates="user")


class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(Date, nullable=False)
    amount = Column(Numeric(14,2), nullable=False)
    description = Column(Text)
    category = Column(String(255))

    # Relationship
    user = relationship("User", back_populates="transactions")


class Budget(Base):
    __tablename__ = "budgets"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    month = Column(String(20))
    income = Column(Numeric(14,2))
    needs = Column(Numeric(14,2))
    wants = Column(Numeric(14,2))
    savings = Column(Numeric(14,2))

    # Relationship
    user = relationship("User", back_populates="budgets")
