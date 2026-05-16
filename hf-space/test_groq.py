# test_groq.py — tạo file này ở thư mục gốc
import asyncio
import os
from dotenv import load_dotenv
from litellm import acompletion

load_dotenv()

async def test():
    print("Testing Groq API...")
    response = await acompletion(
        model="groq/llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Nói 'xin chào' thôi"}],
        api_key=os.getenv("GROQ_API_KEY"),
        stream=False,
    )
    print("Kết quả:", response.choices[0].message.content)

asyncio.run(test())