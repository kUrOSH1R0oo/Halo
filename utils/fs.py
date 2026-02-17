import os
import time

def is_file_ready(file_path: str, wait_time=1, max_retries=5) -> bool:
    """Check if file is fully written and accessible."""
    if not os.path.isfile(file_path):
        return False
    previous_size = -1
    retries = 0
    while retries < max_retries:
        try:
            current_size = os.path.getsize(file_path)
            if current_size == previous_size:
                return True
            previous_size = current_size
            time.sleep(wait_time)
        except Exception:
            retries += 1
            time.sleep(wait_time)
    return False

