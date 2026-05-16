from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse, HTMLResponse
from pathlib import Path
import os

from app.websocket_handler import handle_ws

app = FastAPI()

@app.get("/")
async def index():
    # Đọc index.html và trả về
    html_path = Path("index.html")
    if html_path.exists():
        return FileResponse("index.html")
    return HTMLResponse("<h1>StreamAI is running</h1>")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.websocket("/ws/chat")
async def chat_endpoint(websocket: WebSocket):
    await handle_ws(websocket)