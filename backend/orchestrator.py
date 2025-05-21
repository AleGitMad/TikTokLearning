import requests
import pathlib
import random
import textgen
from videogen import create_video
from tiktokUploadAPI import uploaderCLI

from dotenv import load_dotenv
import os

load_dotenv(dotenv_path='./../ENVIRONMENT.env')  

val = random.randint(1, 4)

queryName = f'queries/query1.txt'
videoName = f'videos/video4.mp4'

res = requests.get("http://localhost:5000/api/prompts/")
res.raise_for_status()
data = res.json()

promptUser = ''
filepath = None

# Cerca il primo prompt disponibile (anche senza file)
for el in reversed(data):
    if el["prompt"]:
        promptUser = el["prompt"]
        # Se c'è almeno un file associato, usa il primo
        if el["files"]:
            filepath = pathlib.Path("uploaded_files") / el["files"][0]["filename"]
        break

# Se nessun prompt, cerca almeno un file orfano
if promptUser == '':
    for el in reversed(data):
        if el["prompt_id"] is None and el["files"]:
            # Prendi il primo file orfano disponibile
            filepath = pathlib.Path("uploaded_files") / el["files"][0]["filename"]
            break

print(f"Prompt: {promptUser}")
print(f"File: {filepath}")

if textgen.double_check(textgen.client, promptUser).text == "allarme":
    print("Prompt non valido")
    exit(1)
    #TODO: send error to frontend

response = textgen.generate_text(textgen.client, queryName, promptUser, filepath)
response_checked = textgen.double_check(textgen.client, response.text)

# Generate video
create_video(
    input_file=response_checked.text,
    background_video=videoName,
    output_file='output/output.mp4'
)

# # Funzione per generare gli hashtag
hash_response = textgen.generate_hashtags(textgen.client, promptUser)
hashtags = hash_response.text.strip().replace('\n', ' ')
hashtags = hashtags + " #easylearning #ripasso #riassunti #fyp #perte"

# Argomenti base
args_base = ["upload", "--user", "mario", "-v", "output.mp4", "-t"]
# Combinazione
args_completi = args_base + [hashtags]
# Upload video to tiktok
uploaderCLI(args_completi)