from sqlalchemy import Boolean, Column, Integer, String
from app.db.base import base
from sqlalchemy.orm import relationship

class User(base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="user")

    portfolios = relationship("Portfolio", cascade="all, delete")
    is_deleted = Column(Boolean, default=False)