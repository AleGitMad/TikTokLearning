from moviepy.editor import *
import os
import random
import audiogenAPI as audiogen
import subgenAPI as subgen
import concurrent.futures
# from moviepy.config import change_settings
import time

# change_settings({"IMAGEMAGICK_BINARY": r"C:\Users\Alessandro\Projects\DoomLearningPy\ImageMagick\magick.exe"})

### BEGIN UTILITY FUNCTIONS ###
def generate_all_audio(segments):
    audio_clips = []
    audio_files = []

    # Select voice randomly and generate audio
    with open("backend/voices.txt", "r") as file:
        righe = [line.strip() for line in file if line.strip()]  # Rimuove righe vuote e spazi
        voce = random.choice(righe)

    def worker(segment, index):
        # Generate audio for each segment
        audio_clip, audio_file = audiogen.generate_audio(voce, segment, index)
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


def run_pipeline(input_text):
    segments = [{'text': r.strip()} for r in input_text.strip().split('\n') if r.strip()]

    print("Starting audio generation...")
    audio_clips, audio_files = generate_all_audio(segments)

    # Concatenate all audio clips
    final_audio = concatenate_audioclips(audio_clips)
    final_audio_file = "temp_combined_audio.mp3"
    final_audio.write_audiofile(final_audio_file)

    # Re-load the final audio file to clean temp files
    from moviepy.editor import AudioFileClip
    final_audio = AudioFileClip(final_audio_file)

    # Generate one subtitle file from the full audio
    print("Generating subtitles...")
    subtitle_file = subgen.generate_subtitles(final_audio_file, "combined.srt")
    print("Subtitles generated.")

    # Clean up temporary files
    for _, audio_file in enumerate(audio_files):
        if os.path.exists(audio_file):
            os.remove(audio_file)
    return final_audio, final_audio_file, subtitle_file


### BEGIN API FUNCTION ###
def create_video(input_file, background_video, output_file):
    # Generate audio and subs
    final_audio, final_audio_file, subtitle_file = run_pipeline(input_file)

    print("Selecting subclip...")
    # Choose a random segment from background video
    bg_clip = VideoFileClip(background_video)
    max_start = bg_clip.duration - final_audio.duration
    start_time = random.uniform(0, max_start)
    end_time = start_time + final_audio.duration
    bg_clip = bg_clip.subclip(start_time, end_time)
    print("Subclip selected.")

    # Esporta il video finale
    bg_clip.write_videofile(output_file, codec='hevc_amf',
                            audio=final_audio_file,
                            bitrate='7500k',
                            audio_bitrate='192k',
                            preset='speed', audio_codec='aac',
                            threads=4, verbose=False,
                            ffmpeg_params=["-vf", "subtitles=combined.srt:force_style='FontName=Verdana-Bold,FontSize=20,MarginV=200'"]
                            )
    # Chiudi le clip e libera le risorse
    bg_clip.close()
    if hasattr(final_audio, 'close'):
        final_audio.close()
    if hasattr(final_audio, 'reader') and hasattr(final_audio.reader, 'close_proc'):
        final_audio.reader.close_proc()
    time.sleep(1)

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
    end_time = start_time + audio_clip.duration
    bg_clip = bg_clip.subclip(start_time, end_time)
    print("Subclip selected.")

    # Esporta il video finale
    bg_clip.write_videofile(output_file, codec='h264_amf',
                            audio=audio_file,
                            bitrate='7500k',
                            audio_bitrate='192k',
                            preset='speed', audio_codec='aac',
                            threads=4, verbose=False,
                            ffmpeg_params=["-vf", "subtitles=combined.srt:force_style='FontName=Verdana-Bold,FontSize=20,MarginV=200'"]
                            )