import redis.asyncio as redis
from fastapi import FastAPI, WebSocket, Request
from contextlib import asynccontextmanager
import asyncio
import json

active_connections = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Avvia il subscriber al startup
    task = asyncio.create_task(redis_subscriber())
    yield
    # Qui puoi aggiungere clean-up se necessario
    task.cancel()

app = FastAPI(lifespan=lifespan)

async def redis_subscriber():
    r = redis.from_url("redis://localhost")
    pubsub = r.pubsub()
    await pubsub.subscribe("progress_channel")
    try:
        while True:
            message = await pubsub.get_message(ignore_subscribe_messages=True, timeout=1)
            if message and message['type'] == 'message':
                data = message['data']
                if isinstance(data, bytes):
                    data = data.decode("utf-8")
                progress_data = json.loads(data)
                session_id = progress_data["session_id"]
                ws = active_connections.get(session_id)
                if ws:
                    await ws.send_json(progress_data)
            await asyncio.sleep(0.01)  # evita busy loop
    except asyncio.CancelledError:
        pass

@app.websocket("/ws/progress/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await websocket.accept()
    active_connections[session_id] = websocket
    try:
        while True:
            await websocket.receive_text()
    except Exception:
        pass
    finally:
        active_connections.pop(session_id, None)

@app.post("/progress/")
async def progress(request: Request):
    data = await request.json()
    session_id = data["session_id"]
    value = data["progress"]
    phase = data["phase"]
    r = redis.from_url("redis://localhost")
    payload = json.dumps({"session_id": session_id, "progress": value, "phase": phase})
    await r.publish("progress_channel", payload)
    await r.close()
    return {"status": "ok"}