import whisper
import os
os.environ["PATH"] += os.pathsep + r"C:\Users\Alessandro\Projects\DoomLearningPy\ffmpeg\bin"

def generate_subtitles(audio, output_file):
    model = whisper.load_model("base")  # oppure "small", "medium"
    result = model.transcribe(audio, word_timestamps=True)
    with open(output_file, 'w') as f:
        for segment in result["segments"]:
            for word in segment["words"]:
                start_time = word['start']
                end_time = word['end']
                text = word['word']
                f.write(f"{start_time:.2f} --> {end_time:.2f}\n{text}\n\n")

def convert_simple_srt(input_path, output_path):
    with open(input_path, 'r', encoding='latin1') as f:
        lines = [line.strip() for line in f if line.strip()]

    output_lines = []
    index = 1

    for i in range(0, len(lines), 2):
        time_line = lines[i]
        text_line = lines[i + 1]

        start, end = time_line.split('-->')
        start = format_timestamp(float(start.strip()))
        end = format_timestamp(float(end.strip()))

        output_lines.append(str(index))
        output_lines.append(f"{start} --> {end}")
        output_lines.append(text_line.strip())
        output_lines.append('')  # blank line
        index += 1

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(output_lines))

def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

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
