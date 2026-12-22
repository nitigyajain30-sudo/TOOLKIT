
from plugins import png_plugin


def detect_fxn(file_path):

    file = open(file_path, "rb")
    file_header = file.read(12)
    file.close()

    # file png hai ki nhi ??
    if file_header.startswith(b"\x89PNG\r\n\x1a\n"):
        return png_plugin

    else:
        return None


def load(file_path):

    plugin = detect_fxn(file_path)

    if plugin is not None:
        print("Plugin loaded:", plugin.__name__)
        return plugin

    else:
        print("No plugin")
        return None


def runner(file_path):

    plugin = load(file_path)

    if plugin is not None:
        plugin.analyze_file(file_path)
