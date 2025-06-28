import requests
import dotenv
import os
import time

# Inizializza dotenv per caricare le variabili d'ambiente
dotenv.load_dotenv(dotenv_path='/app/ENVIRONMENT.env')
access_token = os.getenv("IG_TOKEN")
ig_user_id = "17841475103463824"  # ID dell'utente Instagram, da sostituire con il tuo

def create_container(video_url, caption):

    create_container_url = f"https://graph.instagram.com/v23.0/{ig_user_id}/media"

    data = {
        "video_url": video_url,
        "caption": caption,
        "media_type": "REELS",
        "access_token": access_token
    }

    resp = requests.post(create_container_url, data=data)

    if resp.ok:
        container_id = resp.json().get("id")
        print("Container creato:", container_id)
        return container_id
    else:
        print("Errore nella creazione del container:", resp.status_code, resp.text)

def check_status(container_id):
    status_url = f"https://graph.instagram.com/v23.0/{container_id}?fields=status&access_token={access_token}"
    resp = requests.get(status_url)

    if resp.ok:
        status = resp.json().get("status")
        print("Stato del container:", status)
        return status
    else:
        print("Errore nel controllo dello stato:", resp.status_code, resp.text)
        return None

def upload_video_to_instagram(video_url, caption):

    # Crea il container per il video
    container_id = create_container(video_url, caption)
    print("Uploading...")
    time.sleep(40)
    status = check_status(container_id)
    while status == "IN_PROGRESS":
        print("Uploading...")
        time.sleep(15)
        status = check_status(container_id)
    if status == "FINISHED":
        print("Upload completato con successo.")
    else:
        time.sleep(45)

    url = "https://graph.instagram.com/v23.0/{}/media_publish".format(ig_user_id)
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + access_token
    }
    data = {
        "creation_id": container_id,
    }

    response = requests.post(url, headers=headers, json=data)

    # Stampa la risposta per eventuale debug
    print(response.status_code)
    print(response.json())
    return response.json()