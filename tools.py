from datetime import datetime
import subprocess


def get_current_time():
    return datetime.now().strftime("%I:%M %p")


def open_app(app_name):
    apps = {
        "calculator": "calc.exe",
        "notepad": "notepad.exe"
    }

    app_name = app_name.lower()

    if app_name in apps:
        subprocess.Popen([apps[app_name]])
        return f"{app_name} launch requested successfully."

    return "Application not supported."
