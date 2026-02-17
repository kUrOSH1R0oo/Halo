import os

# Base folder for current user
USER_DIR = os.path.expanduser("~")

# Folders to watch
TARGET_FOLDERS = ["Downloads", "Documents", "Music", "Pictures", "Videos"]

# Skip folders to avoid system corruption
SKIP_FOLDERS = ["AppData", "OneDrive"]

# Log file
LOG_FILE = os.path.join(USER_DIR, "HALO.log")

