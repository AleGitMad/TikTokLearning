from moviepy.editor import *
from gtts import gTTS

def generate_audio(segment, index):
    tts = gTTS(text=segment['text'], lang='it')
    audio_file = f'temp_audio_{index}.mp3'
    tts.save(audio_file)
    
    audio_clip = AudioFileClip(audio_file)
    return audio_clip, audio_file