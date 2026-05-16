# app/main.py
from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.websocket_handler import handle_ws

app = FastAPI()

@app.get("/")
async def index():
    return FileResponse("index.html")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.websocket("/ws/chat")
async def chat_endpoint(websocket: WebSocket):
    await handle_ws(websocket)