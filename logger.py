from datetime import datetime
from config import LOG_FILE

def _timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log_event(message, level="INFO"):
    timestamp = _timestamp()
    log_line = f"[{timestamp}] [{level}] {message}"

    prefix_map = {
        "INFO": "[+]",
        "ALERT": "[!]",
        "SUCCESS": "[✓]",
        "WARNING": "[⚠]",
        "ERROR": "[✗]"
    }

    print(f"{prefix_map.get(level, '[*]')} {log_line}")

    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_line + "\n")
    except Exception as e:
        print(f"[✗] Log write error: {e}")


def log_detection(file_name, event_type, process_name, pid, exe_path, action_taken):
    block = f"""
------------------------------------------------------------
DETECTION REPORT
------------------------------------------------------------
Timestamp      : {_timestamp()}
Honeyfile      : {file_name}
Event          : {event_type}
Process Name   : {process_name}
PID            : {pid}
Executable     : {exe_path}
Action Taken   : {action_taken}
------------------------------------------------------------
"""
    print(block)

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(block + "\n")
