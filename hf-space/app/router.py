# app/router.py
import os
from litellm import Router
from dotenv import load_dotenv

load_dotenv()

llm_router = Router(
    model_list=[
        {
            "model_name": "fast",
            "litellm_params": {
                "model": "groq/llama3-70b-8192",
                "api_key": os.getenv("GROQ_API_KEY"),
            },
        },
        {
            "model_name": "fast",
            "litellm_params": {
                "model": "groq/llama3-8b-8192",
                "api_key": os.getenv("GROQ_API_KEY"),
            },
        },
    ],
    retry_after=3,
    allowed_fails=2,
)