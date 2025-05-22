from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.models import Base, Prompt, UploadedFile
import os
import shutil
from typing import List, Optional
import uuid
import subprocess
import sys
import re


# Carica le variabili d'ambiente


DATABASE_URL = "sqlite:///../data/prompts.db"
UPLOAD_DIRECTORY = "app/data/uploaded_files"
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

@router.post("/upload/")
async def upload_prompt_and_files(
    prompt: Optional[str] = Form(None),
    session_id: str = Form(...),  
    files: Optional[List[UploadFile]] = File(None),
    db: Session = Depends(get_db)
):
    if not prompt and not files:
        raise HTTPException(status_code=400, detail="Devi inviare almeno un prompt o un file.")

    prompt_record = None
    if prompt:
        prompt_record = Prompt(prompt=prompt, session_id=session_id)
        db.add(prompt_record)
        db.commit()
        db.refresh(prompt_record)
        prompt_id = prompt_record.id
    else:
        prompt_id = None

    saved_files = []
    if files:
        for file in files:
            safe_session_id = re.sub(r'[^a-zA-Z0-9_\-]', '_', session_id)
            unique_filename = f"{safe_session_id}_{file.filename}"            
            file_path = os.path.join(UPLOAD_DIRECTORY, unique_filename)
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            uploaded_file = UploadedFile(filename=unique_filename, prompt_id=prompt_id)
            db.add(uploaded_file)
            saved_files.append(unique_filename)
        db.commit()

    script_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'orchestrator.py'))
    try:
        # subprocess.Popen(
        #     ["python", script_path],
        #     stdout=subprocess.DEVNULL,
        #     stderr=subprocess.DEVNULL
        # )
        subprocess.Popen(
            [sys.executable, script_path]
        )

    except Exception as e:
        print(f"Errore avvio orchestrator: {e}")

    return {
        "message": "Dati ricevuti correttamente. L'elaborazione è stata avviata.",
        "prompt_id": prompt_id,
        "files": saved_files
    }

@router.get("/prompts/", summary="Restituisce tutti i prompt e i file associati")
def get_prompts_and_files(db: Session = Depends(get_db)):
    prompts = db.query(Prompt).all()
    data = []
    for prompt in prompts:
        data.append({
            "prompt_id": prompt.id,
            "prompt": prompt.prompt,
            "session_id": prompt.session_id,
            "files": [
                {
                    "file_id": f.id,
                    "filename": f.filename
                } for f in prompt.files
            ]
        })
    # (Opzionale) aggiungi anche file senza prompt
    orphans = db.query(UploadedFile).filter(UploadedFile.prompt_id == None).all()
    if orphans:
        data.append({
            "prompt_id": None,
            "prompt": None,
            "files": [
                {
                    "file_id": f.id,
                    "filename": f.filename
                } for f in orphans
            ]
        })
    return data