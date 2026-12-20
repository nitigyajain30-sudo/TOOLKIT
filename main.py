
import os
import hashlib
from datetime import datetime
from pathlib import Path

from utils import plugin_manager


def file_detection():

    print("\n--- FILE DETECTION ---")

    file_path = input("Enter file path: ").strip().strip('"')

    if not os.path.exists(file_path):
        print("File does not exist!")
        return

    if not os.path.isfile(file_path):
        print("Invalid path")
        return

    file_name = os.path.basename(file_path)
    file_extension = os.path.splitext(file_path)[1]
    file_size = os.path.getsize(file_path)

    print("\nFile Details")
    print("Filename:", file_name)
    print("Extension:", file_extension)
    print("Size:", file_size, "bytes")

    plugin = plugin_manager.load_plugin(file_path)

    if plugin is not None:
        print("File format is supported by our toolkit.")


def digital_forensic_analysis():

    print("---- DIGITAL FORENSIC ANALYSIS ---")

    file_path = input("Enter file path: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("Invalid path\n")
        return

    file_name = os.path.basename(file_path)
    file_size = os.path.getsize(file_path)

    created = datetime.fromtimestamp(os.path.getctime(file_path))
    modified = datetime.fromtimestamp(os.path.getmtime(file_path))

    md5_hash = hashlib.md5()
    sha256_hash = hashlib.sha256()

    file = open(file_path, "rb")

    while True:
        data = file.read(4096)

        if not data:
            break

        md5_hash.update(data)
        sha256_hash.update(data)

    file.close()

    print("\n--- FORENSIC REPORT ---")
    print("Filename:", file_name)
    print("File Size:", file_size, "bytes")
    print("Created:", created)
    print("Last Modified:", modified)
    print("MD5 Hash:", md5_hash.hexdigest())
    print("SHA256 Hash:", sha256_hash.hexdigest())


def embed_data():

    print("\nEmbed data")
    
    


def extract_data():

    print("\nExtract data")


def main():

    while True:

        print("\n**** INFOSEC TOOLKIT ****")
        print("1. File Detection")
        print("2. Digital Forensic Analysis")
        print("3. Embed Data")
        print("4. Extract Data")
        print("5. Perform all")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            file_detection()

        elif choice == "2":
            digital_forensic_analysis()

        elif choice == "3":
            embed_data()

        elif choice == "4":
            extract_data()

        elif choice == "5":
            file_detection()
            digital_forensic_analysis()
            embed_data()
            extract_data()



        elif choice == "6":
            print("Exiting Toolkit...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
