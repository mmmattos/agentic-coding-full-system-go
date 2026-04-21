import os
import shutil


def write_files(base, file_map: dict):
    # 🔥 CLEAN previous generation
    if os.path.exists(base):
        shutil.rmtree(base)

    os.makedirs(base, exist_ok=True)

    # Write fresh files
    for path, content in file_map.items():
        full_path = os.path.join(base, path)

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w") as f:
            f.write(content)