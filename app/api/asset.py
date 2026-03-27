from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.db.deps import get_db
from app.repository.asset  import add_asset, get_assets
from app.schemas.asset import AssetCreate

router = APIRouter(prefix="/asset", tags=["Asset"])

@router.post("/{portfolio_id}")
def add_new_asset(
    portfolio_id: int,
    asset: AssetCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return add_asset(db, portfolio_id, asset.name, asset.type, asset.quantity, asset.buy_price)

@router.get("/{portfolio_id}")
def get_portfolio_assets(
    portfolio_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return get_assets(db, portfolio_id)

