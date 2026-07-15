import os
import shutil

from config import FILE_TYPES
from utils import get_unique_filename
from logger import log_message


def organize_folder(folder_path):

    summary = {}
    total_files = 0

    files = os.listdir(folder_path)

    for file in files:
     
    # Skip hidden files
     if file.startswith("."):
        continue

        full_path = os.path.join(folder_path, file)

        if not os.path.isfile(full_path):
            continue

        _, extension = os.path.splitext(file)
        extension = extension.lower()

        moved = False

        for folder_name, extensions in FILE_TYPES.items():

            if extension in extensions:

                destination = os.path.join(folder_path, folder_name)

                os.makedirs(destination, exist_ok=True)

                new_name = get_unique_filename(destination, file)

                shutil.move(
                    full_path,
                    os.path.join(destination, new_name)
                )

                print(f"✓ {file} → {folder_name}")
                log_message(f"Moved {file} -> {folder_name}")

                summary[folder_name] = summary.get(folder_name, 0) + 1
                total_files += 1

                moved = True
                break

        if not moved:

            destination = os.path.join(folder_path, "Others")

            os.makedirs(destination, exist_ok=True)

            new_name = get_unique_filename(destination, file)

            shutil.move(
                full_path,
                os.path.join(destination, new_name)
            )

            print(f"✓ {file} → Others")
            log_message(f"Moved {file} -> Others")

            summary["Others"] = summary.get("Others", 0) + 1
            total_files += 1

    return summary, total_files