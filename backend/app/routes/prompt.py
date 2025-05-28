from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.models import Base, Prompt, UploadedFile
import os
import shutil
from typing import List, Optional
import re
from tasks import orchestrate_task


# Carica le variabili d'ambiente

DATABASE_URL = "sqlite:///../data/prompts.db"
UPLOAD_DIRECTORY = "/app/data/uploaded_files"
os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post(
    "/upload/",
    summary="Carica un prompt e un file PDF",
    description="Consente di caricare un prompt obbligatorio e, opzionalmente, un file PDF associato a una specifica sessione. Non è possibile caricare file senza prompt. Ogni sessione può avere un solo prompt e un solo file PDF associato."
)
async def upload_prompt_and_file(
    prompt: Optional[str] = Form(None),
    session_id: str = Form(...),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    # Non accettare file senza prompt
    if not prompt:
        raise HTTPException(status_code=400, detail="Il prompt è obbligatorio.")

    # Controlla se già esiste un prompt per la sessione (1:1)
    existing_prompt = db.query(Prompt).filter(Prompt.session_id == session_id).first()
    if existing_prompt:
        raise HTTPException(status_code=400, detail="Esiste già un prompt per questa sessione.")

    # Se ci sono file, verifica che sia solo uno e che sia PDF
    if file:
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="È possibile caricare solo file PDF.")


    # Registra il prompt
    prompt_record = Prompt(prompt=prompt, session_id=session_id)
    db.add(prompt_record)
    db.commit()
    db.refresh(prompt_record)
    prompt_id = prompt_record.id

    saved_file = None
    if file:
        safe_session_id = re.sub(r'[^a-zA-Z0-9_\-]', '_', session_id)
        unique_filename = f"{safe_session_id}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIRECTORY, unique_filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        uploaded_file = UploadedFile(filename=unique_filename, prompt_id=prompt_id)
        db.add(uploaded_file)
        saved_file = unique_filename
        db.commit()

    try:
        task = orchestrate_task.apply_async(args=[session_id])
    except Exception as e:
        print(f"Errore avvio orchestrator: {e}")
        raise HTTPException(status_code=500, detail=f"Errore avvio orchestrator: {e}")

    return {
        "message": "Dati ricevuti correttamente. L'elaborazione è stata avviata.",
        "prompt_id": prompt_id,
        "session_id": session_id,
        "file": saved_file,
        "task_id": task.id
    }

@router.get("/prompts/", summary="Restituisce tutti i prompt e il file associato")
def get_prompts_and_files(db: Session = Depends(get_db)):
    prompts = db.query(Prompt).all()
    data = []
    for prompt in prompts:
        if prompt.file:
            file_info = prompt.file.filename
        else:
            file_info = None
        data.append({
            "prompt_id": prompt.id,
            "prompt": prompt.prompt,
            "session_id": prompt.session_id,
            "file": file_info
        })
    return data