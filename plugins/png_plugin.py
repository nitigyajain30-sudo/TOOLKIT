
import os
from PIL import Image


def analyze_file(file_path):

    print("\n**** PNG FILE ANALYSIS ***")

    image = Image.open(file_path)

    
    print("Image Width:", image.width)
    print("Image Height:", image.height)
    print("Color Mode:", image.mode)

    image.close()
