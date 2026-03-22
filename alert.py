import requests
from datetime import datetime
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, TELEGRAM_ENABLED
from logger import log_event

def send_telegram_alert(file_name, event_type, process_name, pid, exe_path, action):
    msg = f"""
CLOUDTRAP ALERT
File: {file_name}
Event: {event_type}
Process: {process_name}
PID: {pid}
Action: {action}
Time: {datetime.now()}
"""

    if not TELEGRAM_ENABLED:
        print(msg)
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    try:
        requests.post(url, data={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": msg
        })
        log_event("Telegram alert sent", "SUCCESS")
    except Exception as e:
        log_event(f"Telegram error: {e}", "ERROR")
