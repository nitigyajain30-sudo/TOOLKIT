
import os
from PIL import Image


def analyze_file(file_path):

    print("\n**** PNG FILE ANALYSIS ***")

    image = Image.open(file_path)

    print("File Name:", os.path.basename(file_path))
    print("File Size:", os.path.getsize(file_path), "bytes")
    print("File Format:", image.format)
    print("Image Width:", image.width)
    print("Image Height:", image.height)
    print("Color Mode:", image.mode)

    image.close()
