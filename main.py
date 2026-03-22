import sys
import os

# Ensure imports work properly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from logger import log_event
from honeyfile_creator import create_honeyfiles
from monitor import start_monitoring


def main():
    log_event("=== CloudTrap Starting ===", "INFO")

    # Step 1: Create honeyfiles
    paths = create_honeyfiles()

    if not paths:
        log_event("No honeyfiles created. Exiting.", "ERROR")
        return

    # Step 2: Start monitoring
    log_event("Starting real-time monitoring...", "INFO")
    start_monitoring(paths)


if __name__ == "__main__":
    main()
