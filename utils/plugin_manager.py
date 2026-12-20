
from plugins import png_plugin, wav_plugin


def detect_plugin(file_path):

    file = open(file_path, "rb")
    file_header = file.read(12)
    file.close()

    # Check if file is PNG
    if file_header.startswith(b"\x89PNG\r\n\x1a\n"):
        return png_plugin

    # Check if file is WAV
    elif file_header.startswith(b"RIFF") and file_header[8:12] == b"WAVE":
        return wav_plugin

    else:
        return None


def load_plugin(file_path):

    plugin = detect_plugin(file_path)

    if plugin is not None:
        print("Plugin loaded:", plugin.__name__)
        return plugin

    else:
        print("No plugin available for this file.")
        return None
