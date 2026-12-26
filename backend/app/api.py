from fastapi import APIRouter
from models.ollama_client import ask_model
from pydantic import BaseModel


class InputRequest(BaseModel):
    prompt: str
    
router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy"}

@router.post("/input")
async def get_input(data: InputRequest):
    response = ask_model(data.prompt)
    return {"response": {response}}