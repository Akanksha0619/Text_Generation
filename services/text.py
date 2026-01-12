from utils.openai_client import client
from utils.prompt_builder import build_prompt
from models.model import TextRequest, TextResponse
from config.settings import settings

def generate_text_service(request: TextRequest) -> TextResponse:
    prompt = build_prompt(request.topic)

    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return TextResponse(
        topic=request.topic,
        generated_text=response.choices[0].message.content
    )
