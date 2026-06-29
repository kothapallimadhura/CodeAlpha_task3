import os
import shutil
from config import SOURCE_FOLDER, DESTINATION_FOLDER

def move_jpg_files():
    # Check if source folder exists
    if not os.path.exists(SOURCE_FOLDER):
        print(f"Source folder '{SOURCE_FOLDER}' does not exist.")
        return

    # Create destination folder if it doesn't exist
    if not os.path.exists(DESTINATION_FOLDER):
        os.makedirs(DESTINATION_FOLDER)

    moved_files = 0

    # Loop through files in source folder
    for file_name in os.listdir(SOURCE_FOLDER):
        if file_name.lower().endswith(".jpg"):
            source_path = os.path.join(SOURCE_FOLDER, file_name)
            destination_path = os.path.join(DESTINATION_FOLDER, file_name)

            shutil.move(source_path, destination_path)
            moved_files += 1
            print(f"Moved: {file_name}")

    print(f"\nTotal files moved: {moved_files}")

if __name__ == "__main__":
    move_jpg_files()