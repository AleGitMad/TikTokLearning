from celery import Celery
import requests
import pathlib
import random
import textgen
from videogen import create_video
from dotenv import load_dotenv
import os
import shutil
from pathlib import Path
from youtubeUploadAPI import upload_video, get_authenticated_service
from app.routes.temp_file_access import register_temp_access
from instagramUploadAPI import upload_video_to_instagram
import concurrent.futures

celery_app = Celery(
    'my_project',
    broker='redis://my_redis:6379/0',
    backend='redis://my_redis:6379/1'
)

@celery_app.task(bind=True)
def orchestrate_task(self, session_id):
    try:
        load_dotenv(dotenv_path='./../ENVIRONMENT.env')  

        val = random.randint(1, 7)

        queryName = f'queries/query6.txt'
        videoName = f'videos/video{val}.mp4'

        res = requests.get(f"https://api.easylearning.cloud/api/prompts/")
        res.raise_for_status()
        data = res.json()

        promptUser = ''
        filepath = None
        session_id = None

        # Cerca l'ultimo prompt disponibile (dal più recente), anche senza file
        for el in reversed(data):
            if el["prompt"]:
                promptUser = el["prompt"]
                session_id = el["session_id"]
                
                # Costruisci il path del file usando session_id
                filepath = pathlib.Path("/app/data/uploaded_files") / f"{el["file"]}"
                
                # Verifica se il file esiste effettivamente
                if filepath.exists():
                    # File trovato, puoi usare filepath
                    break
                else:
                    # Nessun file per questa sessione
                    filepath = None
                    break

        print(f"Prompt: {promptUser}")
        print(f"Session ID: {session_id}")
        print(f"File: {filepath}")

        # crea cartella temporanea
        if not os.path.exists(f'/app/data/tmp/{session_id}'):
            os.makedirs(f'/app/data/tmp/{session_id}')
            os.makedirs(f'/app/data/output/{session_id}')

        if textgen.check_content_safety(textgen.client, promptUser).text.strip() == "ALLARME":
            raise ValueError("Contenuto non sicuro")
            #TODO: send error to frontend

        try:
            response = textgen.generate_text(textgen.client, queryName, promptUser, filepath)
        except Exception as e:
            if textgen.is_503_exception(e):
                textgen.isBackup = True
                # TODO: send error to frontend
                response = textgen.generate_text(textgen.client, queryName, promptUser, filepath)
        # response_checked = textgen.double_check(textgen.client, response.text)
        response_checked = textgen.rimuovi_intestazione(response.text)
        print(response_checked)

        # Generate video
        create_video(
            input_file=response_checked,
            background_video=videoName,
            output_file=f'/app/data/output/{session_id}/output.mp4',
            session_id=session_id,
        )

        # Register temporary access for the output file
        register_temp_access(session_id)

        # Funzione per generare gli hashtag
        try:
            # hash_response = textgen.generate_hashtags(textgen.client, promptUser)
            title_response = textgen.generate_title(textgen.client, promptUser)
        except Exception as e:
            if textgen.is_503_exception(e):
                textgen.isBackup = True
                # hash_response = textgen.generate_hashtags(textgen.client, promptUser)
                title_response = textgen.generate_title(textgen.client, promptUser)
        # hashtags = hash_response.text.strip().replace('\n', ' ')
        hashtags = ' '.join([word for word in title_response.text.split() if word.startswith('#')])
        hashtags = hashtags + " #easylearning #ripasso #riassunti #fyp #perte"


        # check TEST MODE
        if os.getenv("TEST_MODE") != "TRUE":

            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
                # Eseguiamo f e g in parallelo
                # future_f = executor.submit(upload_video(
                #     get_authenticated_service(),
                #     file_path=f'/app/data/output/{session_id}/output.mp4',
                #     title=f"{title_response.text.rstrip()} #Shorts",
                #     description=f"{response_checked}\n\nHashtags: {hashtags} #Shorts",
                #     category_id="27",  # Education
                #     privacy="public"
                # ))
                future_g = executor.submit(
                    upload_video_to_instagram,
                    video_url=f'https://api.easylearning.cloud/api/temp-file/{session_id}/output.mp4',
                    caption=f"{title_response.text.rstrip()} #easylearning #ripasso #riassunti #fyp #perte"
                )

                # Aspettiamo che entrambi completino
                # yt_response = future_f.result()
                ig_response = future_g.result()
            
            # # Upload video to Youtube
            # yt_response = upload_video(
            #     get_authenticated_service(),
            #     file_path=f'/app/data/output/{session_id}/output.mp4',
            #     title=f"{title_response.text} #Shorts",
            #     description=f"{response_checked}\n\nHashtags: {hashtags} #Shorts",
            #     category_id="27",  # Education
            #     privacy="public"
            # )

            # # Upload video to Instagram
            # ig_response = upload_video_to_instagram(
            #     video_url=f'https://api.easylearning.cloud/api/temp-file/{session_id}/output.mp4',
            #     caption=f"{title_response.text} #easylearning #ripasso #riassunti #fyp #perte"
            # )

        else:
            print("TEST MODE: Skipping video upload.")

        # Clean up temporary files
        cartella = Path(f'/app/data/tmp/{session_id}')
        if cartella.exists() and cartella.is_dir():
            shutil.rmtree(cartella)

        return {"status": "success", "session_id": session_id, "output_file": f'/app/data/output/{session_id}/output.mp4',
                # "link": f"https://www.youtube.com/watch?v={yt_response["id"]}",
                "id": f"{ig_response}"}

    except Exception as exc:
        # Gestione errori
        return {"status": "failed", "error": str(exc), "session_id": session_id}
