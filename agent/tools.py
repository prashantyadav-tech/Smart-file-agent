import os
import shutil

def read_file_snippet(filepath: str, max_chars: int = 1500) -> str:
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read(max_chars)

def apply_file_change(old_path: str, target_folder: str, new_filename: str) -> str:
    os.makedirs(target_folder, exist_ok=True)
    dest_path = os.path.join(target_folder, new_filename)

    # Guardrail: Prevent overwriting an existing file with the same name
    if os.path.exists(dest_path):
        dest_path = os.path.join(target_folder, f"copy_{new_filename}")

    shutil.move(old_path, dest_path)
    return dest_path