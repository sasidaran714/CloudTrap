import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from config import HONEYPOT_DIR
from logger import log_event, log_detection
from process_handler import (
    find_process_using_file,
    find_recent_suspicious_processes,
    terminate_process
)
from alert import send_telegram_alert


class Handler(FileSystemEventHandler):

    def __init__(self, paths):
        self.paths = set(p.lower() for p in paths)

    def handle(self, path, event):
        if path.lower() not in self.paths:
            return

        log_event(f"Suspicious activity: {os.path.basename(path)} ({event})", "ALERT")

        suspects = find_process_using_file(path)

        if not suspects:
            suspects = find_recent_suspicious_processes()

        if not suspects:
            log_event("No process found", "WARNING")
            log_detection(os.path.basename(path), event, "UNKNOWN", 0, "N/A", "No process")
            send_telegram_alert(os.path.basename(path), event, "UNKNOWN", 0, "N/A", "No process")
            return

        for s in suspects:
            action = terminate_process(s["pid"], s["name"])

            log_detection(
                os.path.basename(path),
                event,
                s["name"],
                s["pid"],
                s["exe"],
                action
            )

            send_telegram_alert(
                os.path.basename(path),
                event,
                s["name"],
                s["pid"],
                s["exe"],
                action
            )

    def on_modified(self, event):
        if not event.is_directory:
            self.handle(event.src_path, "MODIFIED")

    def on_deleted(self, event):
        if not event.is_directory:
            self.handle(event.src_path, "DELETED")

    def on_moved(self, event):
        if not event.is_directory:
            self.handle(event.src_path, "RENAMED")


def start_monitoring(paths):
    observer = Observer()
    observer.schedule(Handler(paths), path=HONEYPOT_DIR, recursive=False)
    observer.start()

    log_event(f"Monitoring started on {HONEYPOT_DIR}", "INFO")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
