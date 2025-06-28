import google.cloud.texttospeech as tts
from dotenv import load_dotenv
from moviepy.editor import *

load_dotenv(dotenv_path='/app/ENVIRONMENT.env')

def generate_audio(voice_name: str, segment, index: int, session_id):
    language_code = "-".join(voice_name.split("-")[:2])
    text_input = tts.SynthesisInput(text=segment['text'])
    voice_params = tts.VoiceSelectionParams(
        language_code=language_code, name=voice_name
    )
    audio_config = tts.AudioConfig(audio_encoding=tts.AudioEncoding.LINEAR16,
                                   speaking_rate=1.15)

    client = tts.TextToSpeechClient()
    response = client.synthesize_speech(
        input=text_input,
        voice=voice_params,
        audio_config=audio_config,
    )

    audio_file = f'/app/data/tmp/{session_id}/temp_audio_{index}.mp3'
    with open(audio_file, "wb") as out:
        out.write(response.audio_content)

    audio_clip = AudioFileClip(audio_file)
    return audio_clip, audio_file

def generate_final_audio(voice_name: str, text: str, session_id):
    language_code = "-".join(voice_name.split("-")[:2])
    text_input = tts.SynthesisInput(text=text)
    voice_params = tts.VoiceSelectionParams(
        language_code=language_code, name=voice_name
    )
    audio_config = tts.AudioConfig(audio_encoding=tts.AudioEncoding.LINEAR16,
                                   speaking_rate=1.15)

    client = tts.TextToSpeechClient()
    response = client.synthesize_speech(
        input=text_input,
        voice=voice_params,
        audio_config=audio_config,
    )

    audio_file = f'/app/data/tmp/{session_id}/temp_combined_audio.mp3'
    with open(audio_file, "wb") as out:
        out.write(response.audio_content)

    audio_clip = AudioFileClip(audio_file)
    return audio_clip, audio_file