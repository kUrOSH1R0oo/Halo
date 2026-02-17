import os
import shutil
from utils.logger import log
from utils.fs import is_file_ready
from security.guards import is_system_file, is_hidden
from config import TARGET_FOLDERS, USER_DIR

def get_unique_destination(dest_folder: str, filename: str) -> str:
    """
    Generate a unique filename in the destination folder.
    Example: file.txt -> file(1).txt, file(2).txt, etc.
    """
    base_name, ext = os.path.splitext(filename)
    counter = 1
    unique_name = filename
    while os.path.exists(os.path.join(dest_folder, unique_name)):
        unique_name = f"{base_name}({counter}){ext}"
        counter += 1
    return os.path.join(dest_folder, unique_name)


def organize_file_dynamic(file_path: str) -> None:
    """
    Organize file into a folder named after its extension.
    - Only operates on top-level files in monitored folders.
    - Creates extension folder at the top level of monitored folders.
    - Skips hidden/system files and AppData/OneDrive.
    - Handles duplicate filenames by appending (1), (2), etc.
    """
    try:
        # Only process files
        if not os.path.isfile(file_path):
            return

        # Skip system/hidden files
        if is_system_file(file_path) or is_hidden(file_path):
            return

        # Wait until file is fully ready
        if not is_file_ready(file_path):
            return

        # Determine extension folder name
        file_ext = os.path.splitext(file_path)[1].lower()
        if not file_ext:
            return  # skip files with no extension
        type_folder_name = file_ext.replace(".", "").upper()

        # Determine the monitored root folder (Downloads, Documents, etc.)
        monitored_root = None
        for folder in TARGET_FOLDERS:
            folder_path = os.path.join(USER_DIR, folder)
            # Only consider files directly inside the monitored folder
            if os.path.dirname(file_path) == folder_path:
                monitored_root = folder_path
                break

        if not monitored_root:
            # File is outside monitored folders or in a subfolder — skip
            return

        # Skip if already in correct extension folder
        parent_folder_name = os.path.basename(os.path.dirname(file_path))
        if parent_folder_name.upper() == type_folder_name:
            return

        # Create extension folder if it doesn't exist
        dest_folder = os.path.join(monitored_root, type_folder_name)
        os.makedirs(dest_folder, exist_ok=True)

        # Generate unique filename to avoid overwriting duplicates
        dest_path = get_unique_destination(dest_folder, os.path.basename(file_path))

        # Move file
        shutil.move(file_path, dest_path)
        log(f"Moved {file_path} → {dest_path}")

    except PermissionError:
        pass
    except Exception as e:
        log(f"Skipped {file_path}: {e}")

