from fastapi import APIRouter
from models.model import TextRequest, TextResponse
from services.text import generate_text_service

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Running"}

@router.post("/generate-text", response_model=TextResponse)
def generate_text(request: TextRequest):
    return generate_text_service(request)
