import random
import pathlib
import textgen
from videogen import create_video, create_video_test, test_mix_parallel, test_mix
from tiktokUploadAPI import uploaderCLI
import time


val = random.randint(1, 4)

queryName = f'queries/query1.txt'
videoName = f'videos/video{val}.mp4'

# Obtain response from textgen.py
filepath = pathlib.Path('ari.pdf')
promptUser = f'fondamenti della programmazione ad oggetti'
response = textgen.generate_text(textgen.client, queryName, promptUser, filepath)

response_checked = textgen.double_check(textgen.client, response.text)

# # Generate video
# create_video(
#     input_file=response_checked.text,
#     background_video=videoName,
#     output_file='output/output.mp4'
# )

# # # Test function
# # create_video_test(
# #     background_video='videos/marioHD.mp4',
# #     output_file='output_test.mp4'
# # )

start_time = time.time()
test_mix_parallel(
    input_file=response_checked.text,
    background_video=videoName,
    output_file='output/output.mp4'
)
end_time = time.time()
print(f"Tempo di esecuzione parallel: {end_time - start_time:.2f} secondi")

start_time = time.time()
test_mix(
    input_file=response_checked.text,
    background_video=videoName,
    output_file='output/output.mp4'
)
end_time = time.time()
print(f"Tempo di esecuzione non parallel: {end_time - start_time:.2f} secondi")

# # Funzione per generare gli hashtag
hash_response = textgen.generate_hashtags(textgen.client, promptUser)
hashtags = hash_response.text.strip().replace('\n', ' ')
hashtags = hashtags + " #easylearning #ripasso #riassunti #fyp #perte"

# Argomenti base
args_base = ["upload", "--user", "mario", "-v", "output.mp4", "-t"]
# Combinazione
args_completi = args_base + [hashtags]
# Upload video to tiktok
# uploaderCLI(args_completi)