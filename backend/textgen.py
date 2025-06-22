from google import genai
from google.genai import types
from moviepy.editor import *
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='/app/ENVIRONMENT.env')

GOOGLE_API_KEY=os.getenv('GOOGLE_API_KEY')
client = genai.Client(api_key=GOOGLE_API_KEY)

isBackup = False

def generate_text(client, queryName, promptUser, filepath=None):
    with open(queryName, 'r') as file:
        prompt = file.read()
    
    # Append the user prompt to the file content
    prompt += f"\n{promptUser}"
    contents = [prompt]

    # Se filepath è fornito e il file esiste
    if filepath is not None:
        if filepath.exists():
            contents.insert(0, types.Part.from_bytes(
                data=filepath.read_bytes(),
                mime_type='application/pdf',
            ))

    if isBackup == False:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents
        )
    else:
        response = client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=contents
    )

    print(response.text)
    return response

def generate_hashtags(client, promptUser):
    with open("queries/argomento.txt", 'r') as file:
        prompt = file.read()
    
    # Append the user prompt to the file content
    prompt += f"\n{promptUser}"
    contents = [prompt]

    if isBackup == False:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents
        )
    else:
        response = client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=contents
    )

    print(response.text)
    return response

def double_check(client, old_response):
    with open("queries/double_check.txt", 'r') as file:
        prompt = file.read()
    
    # Append the user prompt to the file content
    prompt += f"\n{old_response}"
    contents = [prompt]

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=contents
    )

    print(response.text)
    return response

def check_content_safety(client, promptUser):
    with open("queries/content_safety.txt", 'r') as file:
        prompt = file.read()
    
    # Append the user prompt to the file content
    prompt += f"\n{promptUser}"
    contents = [prompt]

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=contents
    )
    if response.text.strip() == "ALLARME":
        print("Contenuto non sicuro rilevato!")
        return response
    else:
        print("Contenuto sicuro.")
    return response

def rimuovi_intestazione(testo: str) -> str:
    intestazione = "Ecco il tuo testo:"
    if testo.startswith(intestazione):
        return testo[len(intestazione):].lstrip('\n').lstrip()
    return testo

def is_503_exception(e):
    """
    Ritorna True se l'eccezione contiene un errore 503.
    """
    msg = str(e)
    return "503" in msg or "Service Unavailable" in msg

def generate_title(client, promptUser):
    with open("queries/caption.txt", 'r') as file:
        prompt = file.read()
    
    # Append the user prompt to the file content
    prompt += f"\n{promptUser}"
    contents = [prompt]

    if isBackup == False:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents
        )
    else:
        response = client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=contents
    )

    print(response.text)
    return response