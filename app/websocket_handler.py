import json
import os
import traceback

from dotenv import load_dotenv
from fastapi import WebSocket, WebSocketDisconnect
from litellm import acompletion

from app.cache import SemanticCache

load_dotenv()

cache = SemanticCache()


async def handle_ws(websocket: WebSocket):
    await websocket.accept()
    print("Client connected")

    try:
        while True:
            raw = await websocket.receive_text()
            data = json.loads(raw)
            query = data.get("message", "")

            if not query:
                await websocket.send_json({"type": "error", "content": "Empty message"})
                continue

            cached = await cache.get(query)
            if cached:
                print(f"Cache hit for: {query}")
                await websocket.send_json({"type": "cache_hit", "content": cached})
                continue

            full_response = ""
            await websocket.send_json({"type": "stream_start"})

            try:
                response = await acompletion(
                    model="groq/llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": query}],
                    api_key=os.getenv("GROQ_API_KEY"),
                    stream=True,
                )

                async for chunk in response:
                    delta = chunk.choices[0].delta
                    token = delta.content if delta.content else ""
                    if token:
                        full_response += token
                        await websocket.send_json({"type": "token", "content": token})

                await websocket.send_json({"type": "stream_end"})
                await cache.set(query, full_response)
                print(f"Done. Response: {len(full_response)} chars")

            except Exception as e:
                print(f"LLM ERROR:\n{traceback.format_exc()}")
                await websocket.send_json({"type": "error", "content": str(e)})

    except WebSocketDisconnect:
        print("Client disconnected")