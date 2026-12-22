
from plugins import png_plugin


def load_plugin(file_path):

    file = open(file_path, "rb")
    file_header = file.read(12)
    file.close()

    if file_header.startswith(b"\x89PNG\r\n\x1a\n"):
        print("\n\nPlugin loaded: PNG")
        png_plugin.analyze_file(file_path)

    else:
        print("No plugin found")
