from sqlalchemy.orm import Session
from app.models.portfolio import Portfolio

def create_portfolio(db: Session, name: str, user_id: int):
    portfolio = Portfolio(name=name, user_id=user_id)
    db.add(portfolio)
    db.commit()
    db.refresh(portfolio)
    return portfolio

def get_user_portfolios(db: Session, user_id: int):
    return db.query(Portfolio).filter(Portfolio.user_id == user_id, Portfolio.is_deleted == False).all()

def delete_portfolio(db: Session, portfolio):
    portfolio.is_deleted = True

    for asset in portfolio.assets:
        asset.is_deleted = True
        
    db.commit()
    return {"message": "Portfolio deleted successfully"}