from sqlalchemy.orm import Session
from app.models.asset import Asset

def add_asset(db: Session, portfolio_id: int, data):
    asset = Asset(
        portfolio_id=portfolio_id,
        name=data.name,
        type=data.type,
        quantity=data.quantity,
        buy_price=data.buy_price
    )
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return asset

def get_assets(db: Session, portfolio_id: int):
    return db.query(Asset).filter(Asset.portfolio_id == portfolio_id, Asset.is_deleted == False).all()

#**data.dict().values() is used to unpack the values of 
# the AssetCreate object into a dictionary, which is then
#  passed as keyword arguments to the Asset constructor. 
# This allows us to create an Asset instance with the same 
# fields as the AssetCreate schema, without having to manually 
# specify each field.

