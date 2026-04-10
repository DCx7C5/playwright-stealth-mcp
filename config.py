import os
import platform

USER_DATA_DIR = "../brave_stealth_profile"


def get_brave_path() -> str:
    brave_path = os.getenv("BRAVE_PATH")
    if brave_path:
        return brave_path

    system = platform.system()
    if system == "Windows":
        return r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    elif system == "Darwin":
        return "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
    elif system == "Linux":
        return "/usr/bin/brave-browser"
    return "brave"
