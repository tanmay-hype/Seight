from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.portfolio import Portfolio

def verify_portfolio_owner(db: Session, portfolio_id: int, user_id: int):
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.is_deleted == False
    ).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    if portfolio.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this portfolio")
    return portfolio