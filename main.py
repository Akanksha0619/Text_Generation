from fastapi import FastAPI
from handlers.text import router as text_router

app = FastAPI(title="Text Generation API")

app.include_router(text_router)
