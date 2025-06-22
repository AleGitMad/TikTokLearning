import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
import redis

router = APIRouter()
ACCESS_WINDOW_SECONDS = 300  # tempo di validità in secondi
r = redis.Redis(host='my_redis', port=6379, db=0)


@router.get("/temp-file/{session_id}/output.mp4")
async def get_temp_file(session_id: str):
    file_path = f"/app/data/output/{session_id}/output.mp4"
    key = f"{session_id}/output.mp4"

    # Controllo esistenza file
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File non trovato")

    # Controllo se l'accesso è ancora valido
    if not r.get(key):
        raise HTTPException(status_code=403, detail="Accesso scaduto o non autorizzato")

    return FileResponse(file_path, media_type='application/octet-stream', filename="output.mp4")


def register_temp_access(session_id: str):
    key = f"{session_id}/output.mp4"
    r.setex(key, ACCESS_WINDOW_SECONDS, "1")  # chiave valida per 120s