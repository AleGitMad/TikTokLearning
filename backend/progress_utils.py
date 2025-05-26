import redis.asyncio as redis
import json

async def update_progress(session_id, value, phase):
    r = redis.from_url("redis://localhost")
    data = json.dumps({"session_id": session_id, "progress": value, "phase": phase})
    await r.publish("progress_channel", data)
    await r.close()
