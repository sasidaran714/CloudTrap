import os
import platform
import subprocess
from config import HONEYPOT_DIR, HONEYFILES, HIDE_HONEYFILES
from logger import log_event

def create_honeyfiles():
    paths = []

    # Create directory if not exists
    os.makedirs(HONEYPOT_DIR, exist_ok=True)

    for name, content in HONEYFILES:
        path = os.path.join(HONEYPOT_DIR, name)

        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            paths.append(path)
            log_event(f"Created: {path}")

            # Hide file (Windows only)
            if HIDE_HONEYFILES and platform.system() == "Windows":
                subprocess.run(["attrib", "+H", path])

        except Exception as e:
            log_event(f"Error creating {name}: {e}", "ERROR")

    return paths
