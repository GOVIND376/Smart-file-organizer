import os
import shutil
from pathlib import Path
import json
from config import FILE_CATEGORIES


def get_category(file_extension):
    """Return the category based on the file extension."""
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension.lower() in extensions:
            return category
    return "Other"


def log_move(source, destination):
    """Record every file movement in a log file."""
    log_file = "move_log.json"

    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append({"source": source, "destination": destination})

    with open(log_file, "w") as f:
        json.dump(data, f, indent=4)


def undo_last_move():
    """Revert the last move operation."""
    log_file = "move_log.json"

    if not os.path.exists(log_file):
        print("No move log to undo.")
        return

    with open(log_file, "r") as f:
        data = json.load(f)

    if not data:
        print("No moves to undo.")
        return

    last_move = data.pop()
    shutil.move(last_move["destination"], last_move["source"])

    with open(log_file, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Undo successful: {last_move['destination']} → {last_move['source']}")


def organize_folder(folder_path):
    """Organize files in the given folder by their category."""
    folder = Path(folder_path)

    for file in folder.iterdir():
        if file.is_file():
            category = get_category(file.suffix)
            category_folder = folder / category
            category_folder.mkdir(exist_ok=True)
            destination = category_folder / file.name

            shutil.move(str(file), str(destination))
            log_move(str(file), str(destination))

            print(f"Moved: {file.name} → {category}/")

