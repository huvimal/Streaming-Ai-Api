# test_ws.py
import asyncio
import websockets
import json

async def test():
    uri = "ws://127.0.0.1:8080/ws/chat"
    print("Đang kết nối tới server...")
    
    async with websockets.connect(uri) as ws:
        print("Kết nối thành công!\n")
        
        await ws.send(json.dumps({
            "message": "RAG là gì? Giải thích ngắn gọn.",
            "model": "fast"
        }))
        
        print("Phản hồi từ AI: ", end="", flush=True)
        
        while True:
            msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=30))
            
            if msg["type"] == "stream_start":
                continue
            elif msg["type"] == "token":
                print(msg["content"], end="", flush=True)
            elif msg["type"] == "stream_end":
                print("\n\nStream kết thúc!")
                break
            elif msg["type"] == "cache_hit":
                print(f"[CACHE HIT] {msg['content']}")
                break

asyncio.run(test())