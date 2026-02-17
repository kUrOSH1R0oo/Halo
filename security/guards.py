import os

def is_system_file(file_path: str) -> bool:
    """Skip critical system files."""
    system_files = ["NTUSER.DAT", "ntuser.dat.LOG1", "ntuser.dat.LOG2"]
    return any(os.path.basename(file_path).startswith(f) for f in system_files)

def is_hidden(file_path: str) -> bool:
    """Skip hidden or temp files."""
    name = os.path.basename(file_path)
    return name.startswith(".") or name.endswith(".tmp") or name.endswith(".log")

