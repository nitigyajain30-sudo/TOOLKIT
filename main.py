
import os
import hashlib
from datetime import datetime
from pathlib import Path

from utils import plugin_handler


def file_detection(file_path):

    #"A:\Wallpaper\images.png"



    print("\n--- FILE DETECTION ---")



    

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
    plugin_handler.load_plugin(file_path)
    

def digital_forensic_analysis(file_path):

    


    

    if not os.path.isfile(file_path):
        print("Invalid path\n")
        return

    

    created = datetime.fromtimestamp(os.path.getctime(file_path))
    modified = datetime.fromtimestamp(os.path.getmtime(file_path))

    h1 = hashlib.md5()
    h2 = hashlib.sha256()

    file = open(file_path, "rb")

    while True:
        data = file.read(4096)

        if not data:
            break

        h1.update(data)
        h2.update(data)

    file.close()

    print("\n--- FORENSIC REPORT ---")


    
    print("Created:", created)

    print("Last Modified:", modified)
    print("MD5 Hash:", h1.hexdigest())
    print("SHA256 Hash:", h2.hexdigest())






def main():

    while True:

        print("\n**** INFOSEC TOOLKIT ****")

        print("1. Analysis")
        print("2. Embed Hidden Data")
        print("3. Extract Hidden Data")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            file_path = input("Enter file path: ").strip().strip('"')
            file_detection(file_path)
            digital_forensic_analysis(file_path)

        elif choice == "2":
           # embed_data()
             print("--")
        elif choice == "3":
            # extract_data()
             print("--")

        elif choice == "4":
            print("Exiting Toolkit...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
