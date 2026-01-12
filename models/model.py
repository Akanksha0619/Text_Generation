from pydantic import BaseModel

class TextRequest(BaseModel):
    topic: str

class TextResponse(BaseModel):
    topic: str
    generated_text: str
