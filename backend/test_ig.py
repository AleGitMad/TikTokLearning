import requests
import dotenv
import os

# Inizializza dotenv per caricare le variabili d'ambiente
dotenv.load_dotenv(dotenv_path='C:\\Users\\Alessandro\\Projects\\DoomLearningPy\\ENVIRONMENT.env')
access_token = os.getenv("IG_TOKEN")

url = "https://graph.instagram.com/v23.0/me"
params = {
    "fields": "user_id,username",
    "access_token": access_token
}

response = requests.get(url, params=params)

print("Status:", response.status_code)
print("Risposta:", response.json())