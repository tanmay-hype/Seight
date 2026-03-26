from app.db.base import base 
from app.db.session import engine

from app.models import user

def init_db():
    base.metadata.create_all(bind=engine)

