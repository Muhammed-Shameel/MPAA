from app.api import router as api_router
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Welcome to the home page"}

app.include_router(api_router)
