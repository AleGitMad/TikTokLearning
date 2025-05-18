from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import transcribe
from app.routes.prompt import router as prompt_router  # importa il nuovo router

app = FastAPI(
    title="DoomLearning API",
    description="Backend per trascrizione audio e funzionalità AI",
    version="1.0.0",
)

# Configurazione CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # aggiorna se necessario
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Includi le route
app.include_router(transcribe.router, prefix="/api", tags=["Transcription"])
app.include_router(prompt_router, prefix="/api", tags=["Prompt & Files"])  # usa qui il nuovo router
