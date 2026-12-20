
import os
from pathlib import Path


def detect_file():
    file_path = input("\nEnter the full path of the file: ").strip()
    
    # Remove quotes if the user pastes a quoted Windows path
    file_path = file_path.strip('"')

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        print("\nError: File does not exist!")
        return

    if not path.is_file():
        print("\nError: The given path is not a file!")
        return

    # Extract file information
    file_name = path.name
    extension = path.suffix.lower()
    file_size = os.path.getsize(path)

    # Identify file category using extension
    file_types = {
        ".png": "PNG Image",
        ".jpg": "JPEG Image",
        ".jpeg": "JPEG Image",
        ".wav": "WAV Audio",
        ".mp3": "MP3 Audio",
        ".pdf": "PDF Document",
        ".txt": "Text File",
        ".docx": "Word Document",
        ".mp4": "MP4 Video",
        ".zip": "ZIP Archive"
    }

    file_type = file_types.get(extension, "Unknown File Type")

    # Display results
    print("\n========== FILE DETAILS ==========")
    print(f"File Name   : {file_name}")
    print(f"Extension   : {extension}")
    print(f"File Type   : {file_type}")
    print(f"File Size   : {file_size} bytes")
    print(f"File Location: {path.resolve()}")
    print("=================================")
