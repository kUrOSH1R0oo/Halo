import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from config import USER_DIR, TARGET_FOLDERS, SKIP_FOLDERS
from organizer.dynamic_organizer import organize_file_dynamic
from utils.logger import log

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            if any(skip in event.src_path for skip in SKIP_FOLDERS):
                return
            organize_file_dynamic(event.src_path)  # Only pass file_path

def initial_scan():
    """Scan TARGET_FOLDERS and organize existing top-level files only."""
    for folder in TARGET_FOLDERS:
        folder_path = os.path.join(USER_DIR, folder)
        if not os.path.exists(folder_path):
            continue

        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)
            if os.path.isfile(item_path):
                organize_file_dynamic(item_path)  # Only pass file_path
            # Skip subfolders completely

if __name__ == "__main__":
    # Organize existing files
    initial_scan()

    # Start live monitoring
    observer = Observer()
    for folder in TARGET_FOLDERS:
        folder_path = os.path.join(USER_DIR, folder)
        if os.path.exists(folder_path):
            observer.schedule(Handler(), folder_path, recursive=False)  # Only top-level

    observer.start()
    log("Halo started...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

