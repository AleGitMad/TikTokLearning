from google import genai
from google.genai import types
from moviepy.editor import *
import os
import pathlib
from dotenv import load_dotenv
import random

load_dotenv(dotenv_path='ENVIRONMENT.env')

GOOGLE_API_KEY=os.getenv('GOOGLE_API_KEY')
client = genai.Client(api_key=GOOGLE_API_KEY)

filepath = pathlib.Path('ari.pdf')

promptUser = f'spiegami come si sviluppò il fascismo nel dopoguerra in italia'

def generate_text(client, queryName):
    with open(queryName, 'r') as file:
        prompt = file.read()
    if filepath.exists():
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[
                types.Part.from_bytes(
                    data=filepath.read_bytes(),
                    mime_type='application/pdf',
                ),
                prompt,
                promptUser]
        )
    else:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[
                prompt,
                promptUser]
        )
    print(response.text)
    return response