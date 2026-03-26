from fastapi import FastAPI

from app.db.init_db import init_db

app = FastAPI()


@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
def home():
    return {"message": "DB connected successfully!"}

