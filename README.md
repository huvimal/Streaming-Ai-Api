# Streaming chat API

A small FastAPI service that streams an AI answer to the browser word by word over a WebSocket. The model is Llama 3.3 70B on Groq, called through LiteLLM.

```mermaid
flowchart LR
    B[Browser] -->|question| W[WebSocket /ws/chat]
    W --> C{Same question asked before?}
    C -->|yes| B
    C -->|no| G[Groq] -->|one piece at a time| B
```

## Run it

```bash
pip install -r requirements.txt
echo "GROQ_API_KEY=your-key" > .env
uvicorn app.main:app --port 8000      # http://127.0.0.1:8000
```

## Messages

Send `{"message": "your question"}`. The server replies with a series of JSON messages:

| Type | Meaning |
| --- | --- |
| `stream_start`, `token`, `stream_end` | The answer, one piece at a time |
| `cache_hit` | The complete answer to a question that was asked before |
| `error` | What went wrong |

## Files

- `app/main.py`: the page, the health check and the WebSocket route
- `app/websocket_handler.py`: streaming and caching
- `app/cache.py`: answers kept in memory, matched by the exact question
- `hf-space/`: the copy prepared for Hugging Face Spaces

## Limits

- There is no login and no request limit, and each question is answered without memory of the previous ones.
- The cache never expires and is lost on restart.
- `app/router.py` and the Redis service in `docker-compose.yml` are not used yet.

[ModelRouter](https://github.com/huvimal/ModelRouter) continues this idea with fallback, budgets, caching per client and tests.
