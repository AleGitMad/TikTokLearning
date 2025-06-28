from moviepy.editor import *
import os
import random
import audiogenAPI as audiogen
import subgenAPI as subgen
import concurrent.futures
import time
from progress_utils import update_progress
from moviepy.editor import AudioFileClip
import numpy as np
from CompAudioClip import CompAudioClip

TARGET_FPS = 44100

### BEGIN UTILITY FUNCTIONS ###
def generate_all_audio(segments, session_id):
    audio_clips = []
    audio_files = []

    # Select voice randomly and generate audio
    with open("voices.txt", "r") as file:
        righe = [line.strip() for line in file if line.strip()]  # Rimuove righe vuote e spazi
        voce = random.choice(righe)

    def worker(segment, index):
        # Generate audio for each segment
        audio_clip, audio_file = audiogen.generate_audio(voce, segment, index, session_id)
        print(f"Audio generated for segment {index}: {audio_file}")
        return index, audio_clip, audio_file

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(worker, segment, i) for i, segment in enumerate(segments)]
        for future in concurrent.futures.as_completed(futures):
            index, audio_clip, audio_file = future.result()
            audio_clips.append((index, audio_clip))
            audio_files.append((index, audio_file))

    # Sort to maintain original order
    audio_clips.sort(key=lambda x: x[0])
    audio_files.sort(key=lambda x: x[0])

    return [clip for _, clip in audio_clips], [file for _, file in audio_files]

def silent_clip(duration=0.1):
    return AudioClip(
        lambda t: np.zeros((t.shape[0], 2)) if not np.isscalar(t) else np.array([0.0, 0.0]),
        duration=duration
    ).set_fps(TARGET_FPS)

def concatenate_audio_clips(audio_clips):
    silence = silent_clip()

    # Inserisce 100 ms di silenzio tra ciascuna clip
    clips_with_silence = []
    for i, clip in enumerate(audio_clips):
        clips_with_silence.append(clip)
        if i < len(audio_clips) - 1:
            clips_with_silence.append(silence)

    audio_clips = [c.set_fps(TARGET_FPS).audio_fadein(0.1).audio_fadeout(0.1) for c in clips_with_silence]

    durations = [c.duration for c in audio_clips]
    tt = np.cumsum([0]+durations)  # start times, and end time.
    newclips = [c.set_start(t) for c, t in zip(audio_clips, tt)]

    result = CompAudioClip(newclips).set_duration(tt[-1])

    fpss = [c.fps for c in audio_clips if getattr(c, 'fps', None)]
    result.fps = max(fpss) if fpss else None
    return result

def run_pipeline(input_text, session_id):
    segments = [{'text': r.strip()} for r in input_text.strip().split('\n') if r.strip()]

    print("Starting audio generation...")
    audio_clips, audio_files = generate_all_audio(segments, session_id)

    # Concatenate all audio clips
    final_audio = concatenate_audio_clips(audio_clips)
    final_audio_file = f"/app/data/tmp/{session_id}/temp_combined_audio.mp3"
    final_audio.write_audiofile(final_audio_file)
    # update_progress(session_id, 20, 1)

    # Re-load the final audio file to clean temp files
    final_audio = AudioFileClip(final_audio_file)

    # Generate one subtitle file from the full audio
    print("Generating subtitles...")
    subtitle_file = subgen.generate_subtitles(final_audio_file, f"/app/data/tmp/{session_id}/combined.srt")
    print("Subtitles generated.")
    # update_progress(session_id, 40, 2)

    # Clean up temporary files
    if os.getenv("TEST_MODE") != "TRUE":
        for _, audio_file in enumerate(audio_files):
            if os.path.exists(audio_file):
                os.remove(audio_file)
    return final_audio, final_audio_file, subtitle_file


### BEGIN API FUNCTION ###
def create_video(input_file, background_video, output_file, session_id):
    # Generate audio and subs
    final_audio, final_audio_file, subtitle_file = run_pipeline(input_file, session_id)
    subtitle_path = os.path.abspath(subtitle_file)

    print("Selecting subclip...")
    # Choose a random segment from background video
    bg_clip = VideoFileClip(background_video)
    max_start = bg_clip.duration - final_audio.duration
    start_time = random.uniform(0, max_start)
    end_time = start_time + final_audio.duration
    bg_clip = bg_clip.subclip(start_time, end_time)
    print("Subclip selected.")

    # Esporta il video finale
    bg_clip.write_videofile(output_file, codec='libx264',
                            audio=final_audio_file,
                            bitrate='7500k',
                            audio_bitrate='192k',
                            preset='ultrafast', audio_codec='aac',
                            threads=4, verbose=False,
                            ffmpeg_params=["-vf", f"subtitles={subtitle_path}:force_style='FontName=Montserrat,FontSize=24,MarginV=200,Outline=1,Shadow=1'"]
                            )
    # Chiudi le clip e libera le risorse
    bg_clip.close()
    if hasattr(final_audio, 'close'):
        final_audio.close()
    if hasattr(final_audio, 'reader') and hasattr(final_audio.reader, 'close_proc'):
        final_audio.reader.close_proc()
    time.sleep(1)
    # update_progress(session_id, 60, 3)

    # Pulisce i file temporanei
    if os.path.exists(subtitle_file):
        os.remove(subtitle_file)
    if os.path.exists(final_audio_file):
        os.remove(final_audio_file)


### BEGIN TEST FUNCTION ###
def create_video_test(background_video, output_file):

    audio_file = "temp_combined_audio.mp3"
    audio_clip = AudioFileClip(audio_file)

    print("Selecting subclip...")
    # Choose a random segment from background video
    bg_clip = VideoFileClip(background_video)
    max_start = bg_clip.duration - audio_clip.duration
    start_time = random.uniform(0, max_start)
    end_time = start_time + audio_clip.duration - 120
    bg_clip = bg_clip.subclip(start_time, end_time)
    print("Subclip selected.")

    # Esporta il video finale
    bg_clip.write_videofile(output_file, codec='h264_amf',
                            audio=audio_file,
                            bitrate='7500k',
                            audio_bitrate='192k',
                            preset='speed', audio_codec='aac',
                            threads=4, verbose=False,
                            ffmpeg_params=["-vf", "subtitles=combined.srt:fontsdir='C\\:/Users/Alessandro/Projects/DoomLearningPy/font':fontfile=TikTokDisplay-Bold.ttf'"]
                            )