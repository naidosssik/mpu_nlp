import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from openai import OpenAI, APIError, APITimeoutError
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(title='LLM Proxy', version='1.0.0')

class AskRequest(BaseModel):
    query: str

    @field_validator('query')
    @classmethod
    def validate_query(cls, value: str) -> str:
        if not value.strip():
            raise ValueError('Query must not be empty')
        return value.strip()

class AskResponse(BaseModel):
    answer: str

@app.post('/ask', response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    # Параметры подключения берутся из окружения.
    config = {key: os.getenv(key) for key in ('API_KEY', 'BASE_URL', 'MODEL')}
    if not all(config.values()):
        raise HTTPException(503, 'LLM configuration is missing')
    try:
        with OpenAI(api_key=config['API_KEY'], base_url=config['BASE_URL'], timeout=120.0, max_retries=0) as client:
            response = client.chat.completions.create(
                model=config['MODEL'],
                messages=[{'role': 'user', 'content': request.query}],
            )
        answer = response.choices[0].message.content if response.choices else None
        if not answer:
            raise HTTPException(502, 'LLM returned an empty answer')
        return AskResponse(answer=answer)
    except APITimeoutError:
        raise HTTPException(504, 'LLM request timed out')
    except APIError:
        raise HTTPException(502, 'LLM request failed')
