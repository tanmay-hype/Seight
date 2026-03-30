from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.db.deps import get_db
from app.repository.asset  import add_asset, get_assets
from app.schemas.asset import AssetCreate
from app.core.permissions import verify_portfolio_owner


router = APIRouter(prefix="/asset", tags=["Asset"])

@router.post("/{portfolio_id}")
def add_new_asset(
    portfolio_id: int,
    data: AssetCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    verify_portfolio_owner(db, portfolio_id, user.id)
    return add_asset(db, portfolio_id, data)

@router.get("/{portfolio_id}")
def get_portfolio_assets(
    portfolio_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    verify_portfolio_owner(db, portfolio_id, user.id)   
    return get_assets(db, portfolio_id)

