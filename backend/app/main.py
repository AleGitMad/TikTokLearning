from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import transcribe
from app.routes.prompt import router as prompt_router  # importa il nuovo router
# from app.routes.progress import router as progress_router
from app.routes.temp_file_access import router as temp_file_router



app = FastAPI(
    title="EasyLearning API",
    description="Backend per generazione testo, audio e video tramite AI",
    version="1.0.0",
)

# Configurazione CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://easylearning.cloud"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Includi le route
app.include_router(transcribe.router, prefix="/api", tags=["Transcription"])
app.include_router(prompt_router, prefix="/api", tags=["Prompt & Files"])  # usa qui il nuovo router
# app.include_router(progress_router)
app.include_router(temp_file_router, prefix="/api", tags=["Temporary File Access"])