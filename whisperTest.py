import whisper
import os
os.environ["PATH"] += os.pathsep + r"C:\Users\Alessandro\Projects\DoomLearningPy\ffmpeg\bin"

model = whisper.load_model("base")  # oppure "small", "medium"
result = model.transcribe("temp_audio_0.mp3", word_timestamps=True)

for segment in result["segments"]:
    for word in segment["words"]:
        print(f"{word['word']} - start: {word['start']}s - end: {word['end']}s")