import assemblyai as aai
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path='ENVIRONMENT.env')
aai.settings.api_key=os.getenv('ASSEMBLYAI_API_KEY')

# audio_file = "temp_audio_5.mp3"


### BEGIN UTILITY FUNCTIONS ###
def convert_time_range(start_ms: str, end_ms: str) -> str:
    def ms_to_srt_time(ms):
        hours = ms // 3600000
        minutes = (ms % 3600000) // 60000
        seconds = (ms % 60000) // 1000
        milliseconds = ms % 1000
        return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"

    start = ms_to_srt_time(start_ms)
    end = ms_to_srt_time(end_ms)
    return f"{start} --> {end}"


def convert_srt_to_uppercase(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as infile:
        lines = infile.readlines()

    with open(output_path, 'w', encoding='utf-8') as outfile:
        for line in lines:
            if line.strip() == "":
                outfile.write("\n")
            elif "-->" in line:
                outfile.write(line)  # lascia i timestamp inalterati
            elif line.strip().isdigit():
                outfile.write(line)  # lascia il numero della sequenza inalterato
            else:
                outfile.write(line.upper())  # converte in maiuscolo il testo


### BEGIN API FUNCTION ###
def generate_subtitles(audio, output_file):
    config = aai.TranscriptionConfig(language_code="it", speech_model=aai.SpeechModel.universal)
    transcript = aai.Transcriber(config=config).transcribe(audio)
    with open(output_file, "w", encoding="utf-8") as f:
        for i, word in enumerate(transcript.words, start=1):
            srt_line = convert_time_range(word.start, word.end)
            wr = word.text.replace(',', '').replace('.', '')
            f.write(f"{i}\n{srt_line}\n{wr}\n\n")
    convert_srt_to_uppercase(output_file, output_file)
    return output_file