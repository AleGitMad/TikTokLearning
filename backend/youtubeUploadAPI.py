import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

# Percorso al token già salvato (modifica se necessario)
TOKEN_FILE = "/app/backend/token.json"
CLIENT_SECRETS_FILE = "/app/backend/client_secret.json"  # Non serve in questo caso, ma tienilo per future necessità
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def get_authenticated_service():
    if not os.path.exists(TOKEN_FILE):
        raise RuntimeError(f"Token file non trovato: {TOKEN_FILE}. Esegui prima l'autenticazione OAuth.")
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    return build("youtube", "v3", credentials=creds)

def upload_video(youtube, file_path, title, description, category_id="27", privacy="unlisted"):
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "categoryId": category_id
        },
        "status": {
            "privacyStatus": privacy
        }
    }
    media = MediaFileUpload(file_path, chunksize=-1, resumable=True, mimetype="video/*")
    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Upload progress: {int(status.progress() * 100)}%")
    print("Upload complete. Video ID:", response["id"])
    return response

# if __name__ == "__main__":
#     youtube = get_authenticated_service()
#     # Sostituisci "test_video.mp4" con il percorso del tuo video di test
#     upload_video(
#         youtube,
#         file_path="backend/videos/video8.mp4",
#         title,
#         description="Video di test caricato tramite YouTube Data API e token persistente.",
#         category_id="27",  # Education
#         privacy="public"  # Puoi impostare "public" o "private" a seconda delle necessità
#     )
