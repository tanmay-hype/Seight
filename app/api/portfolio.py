from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.portfolio import PortfolioCreate
from app.db.deps import get_db
from app.repository.portfolio import create_portfolio, get_user_portfolios
from app.core.dependencies import get_current_user
from app.core.permissions import verify_portfolio_owner
from app.repository.portfolio import delete_portfolio

router = APIRouter(prefix="/portfolio", tags=["portfolio"])

@router.post("/")
def create_new_portfolio(
    data: PortfolioCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return create_portfolio(db, data.name, user.id)

@router.get("/")
def get_my_portfolios(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return get_user_portfolios(db, user.id)

@router.delete("/{portfolio_id}")
def delete_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    portfolio = verify_portfolio_owner(db, portfolio_id, user.id)
    return delete_portfolio(db, portfolio)
