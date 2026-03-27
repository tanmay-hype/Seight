from fastapi import FastAPI
from app.api import auth, user
from app.db.init_db import init_db
from app.api import admin
from app.api import portfolio
from app.api import asset

app = FastAPI()

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(admin.router)
app.include_router(portfolio.router)
app.include_router(asset.router)

@app.on_event("startup")
def on_startup():
        init_db()

@app.get("/")
def home():
    return {"message": "Auth System is running!"}

