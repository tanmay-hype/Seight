from sqlalchemy import Boolean, Column, Integer, String, ForeignKey # Import ForeignKey for defining relationships between tables
from app.db.base import base 
from sqlalchemy.orm import relationship # Import relationship for defining relationships between tables

class Portfolio(base):
    __tablename__ = "portfolios"  # Define the table name for the Portfolio model

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    assets = relationship("Asset", cascade="all, delete")
    is_deleted = Column(Boolean, default=False)


