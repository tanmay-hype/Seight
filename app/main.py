from fastapi import FastAPI
from app.api import auth
from app.db.init_db import init_db

app = FastAPI()

app.include_router(auth.router)

@app.on_event("startup")
def on_startup():
        init_db()

@app.get("/")
def home():
    return {"message": "Auth System is running!"}

