import os

# Directory where honeyfiles will be placed
HONEYPOT_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "CloudTrap_Honeypot")

# Honeyfile definitions (decoy files)
HONEYFILES = [
    ("passwords.txt",
     "=== CONFIDENTIAL — DO NOT SHARE ===\n"
     "admin : Sup3rS3cret!2025\n"
     "root  : P@ssw0rd#999\n"
     "user  : Welcome@123\n"),

    ("finance_2025.pdf",
     "%PDF-1.4 fake-header\n"
     "Annual Revenue : $4,320,000\n"
     "Net Profit     : $1,120,000\n"
     "Bank Acct      : 9283-0192-4455\n"),

    ("bank_details.docx",
     "PK fake-docx-header\n"
     "Account Holder : John M. Smith\n"
     "IFSC           : SBIN0001234\n"
     "Account No     : 30294817263\n"
     "Balance        : $87,410.52\n"),
]

# Hide files (Windows only)
HIDE_HONEYFILES = False

# Whitelisted processes (never kill these)
WHITELISTED_PROCESSES = [
    "system","system idle process","registry","smss.exe","csrss.exe",
    "wininit.exe","services.exe","lsass.exe","svchost.exe","explorer.exe",
    "dwm.exe","taskhostw.exe","shellexperiencehost.exe","searchui.exe",
    "runtimebroker.exe","conhost.exe","cmd.exe","powershell.exe",
    "python.exe","pythonw.exe","code.exe",
]

# Telegram bot settings
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"
TELEGRAM_ENABLED = False

# Log file path
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs.txt")
