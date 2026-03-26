from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Seight API is running!"}

