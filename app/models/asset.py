from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
from app.db.base import base

class Asset(base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)
    quantity = Column(Integer)
    buy_price = Column(Integer)
    
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    is_deleted = Column(Boolean, default=False)
