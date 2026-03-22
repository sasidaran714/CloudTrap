import psutil
import platform
from config import WHITELISTED_PROCESSES
from logger import log_event

def find_process_using_file(filepath):
    suspects = []

    for proc in psutil.process_iter(["pid", "name", "exe"]):
        try:
            for f in proc.open_files():
                if f.path.lower() == filepath.lower():
                    suspects.append({
                        "name": proc.info["name"],
                        "pid": proc.pid,
                        "exe": proc.info["exe"]
                    })
        except:
            pass

    return suspects


def find_recent_suspicious_processes():
    suspects = []

    for proc in psutil.process_iter(["pid", "name", "exe"]):
        try:
            if proc.io_counters().write_bytes > 10 * 1024 * 1024:
                if proc.info["name"].lower() not in WHITELISTED_PROCESSES:
                    suspects.append({
                        "name": proc.info["name"],
                        "pid": proc.pid,
                        "exe": proc.info["exe"]
                    })
        except:
            pass

    return suspects


def is_whitelisted(name):
    return name.lower() in WHITELISTED_PROCESSES


def terminate_process(pid, name):
    if is_whitelisted(name):
        log_event(f"Skipped (whitelisted): {name}", "WARNING")
        return "Skipped"

    try:
        proc = psutil.Process(pid)
        proc.terminate()
        log_event(f"Killed: {name} [PID {pid}]", "SUCCESS")
        return "Killed"

    except psutil.NoSuchProcess:
        return "Already exited"

    except psutil.AccessDenied:
        if platform.system() == "Windows":
            import subprocess
            try:
                subprocess.run(["taskkill", "/F", "/PID", str(pid)])
                return "Force killed"
            except:
                return "Failed to kill"
        return "Access denied"

    except Exception as e:
        log_event(f"Error: {e}", "ERROR")
        return "Error"
