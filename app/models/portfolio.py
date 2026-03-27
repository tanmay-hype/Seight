from sqlalchemy import Column, Integer, String, ForeignKey # Import ForeignKey for defining relationships between tables
from app.db.base import base 

class Portfolio(base):
    __tablename__ = "portfolios"  # Define the table name for the Portfolio model

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))

