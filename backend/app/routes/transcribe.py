from fastapi import APIRouter, UploadFile, File
from subgenAPI import transcribe_audio

router = APIRouter()

@router.post("/transcribe/")
async def transcribe(file: UploadFile = File(...)):
    # Legge il file audio come oggetto binario
    audio_bytes = await file.read()
    # Passa il contenuto binario alla funzione di trascrizione
    transcript_text = transcribe_audio(audio_bytes)
    return {"transcript": transcript_text}
