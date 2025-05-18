import assemblyai as aai
from dotenv import load_dotenv
import os
import re
from datetime import datetime, timedelta

load_dotenv(dotenv_path='./../ENVIRONMENT.env')
aai.settings.api_key=os.getenv('ASSEMBLYAI_API_KEY')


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



def parse_srt_time(timestr):
    return datetime.strptime(timestr, "%H:%M:%S,%f")

def format_srt_time(dt):
    return dt.strftime("%H:%M:%S,%f")[:-3]

def shift_srt_times(srt_text, time_offset, index_offset):
    output_lines = []
    current_index = index_offset

    for block in srt_text.strip().split("\n\n"):
        lines = block.strip().split("\n")
        if len(lines) < 2:
            continue
        
        current_index += 1
        time_line = lines[1]
        start_str, end_str = re.match(r"(.+) --> (.+)", time_line).groups()
        
        start_time = parse_srt_time(start_str) + time_offset
        end_time = parse_srt_time(end_str) + time_offset
        
        new_time_line = f"{format_srt_time(start_time)} --> {format_srt_time(end_time)}"
        
        output_lines.append(str(current_index))
        output_lines.append(new_time_line)
        output_lines.extend(lines[2:])
        output_lines.append("")  # Separatore tra blocchi

    return "\n".join(output_lines), current_index, end_time

def merge_srt_files(srt_paths, output_path="combined.srt"):
    full_output = []
    time_offset = timedelta()
    index_offset = 0
    last_end_time = datetime.strptime("00:00:00,000", "%H:%M:%S,%f")

    for path in srt_paths:
        with open(path, "r", encoding="utf-8") as f:
            srt_text = f.read()
        
        shifted_text, index_offset, last_end_time = shift_srt_times(
            srt_text, time_offset, index_offset
        )
        full_output.append(shifted_text)

        # update time_offset with the end time of the last subtitle
        time_offset = last_end_time - datetime.strptime("00:00:00,000", "%H:%M:%S,%f")

    final_output = "\n".join(full_output).strip()

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(final_output)

    return output_path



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

def transcribe_audio(audio):
    config = aai.TranscriptionConfig(language_code="it", speech_model=aai.SpeechModel.universal)
    transcript = aai.Transcriber(config=config).transcribe(audio)

    return transcript.text