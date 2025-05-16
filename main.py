import random
import pathlib
import textgen
from videogen import create_video, create_video_test
from tiktokUploadAPI import uploaderCLI

# val = random.randint(1, 4)

# queryName = f'queries/query2.txt'
# videoName = f'videos/video{val}.mp4'

# # Obtain response from textgen.py
# filepath = pathlib.Path('ari.pdf')
# promptUser = f''
# response = textgen.generate_text(textgen.client, queryName, promptUser, filepath)

# create_video(
#     input_file=response.text,
#     background_video=videoName,
#     output_file='output.mp4'
# )

# # Test function
# create_video_test(
#     background_video='videos/marioHD.mp4',
#     output_file='output_test.mp4'
# )

uploaderCLI(["show", "-v"])