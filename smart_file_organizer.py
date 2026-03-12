import os
import shutil
import sys
from datetime import datetime

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
    "Programs": [".exe", ".msi"]
}

print("===== SMART FILE ORGANIZER =====")

if len(sys.argv) > 1:
    folder_path = sys.argv[1]
else:
    folder_path = input("Enter folder path to organize: ")
log_file = open("organizer_log.txt", "a")
log_file.write(f"\n\nRun on {datetime.now()}\n")

total_files = 0
moved_files = 0

for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):
        continue

    total_files += 1
    file_extension = os.path.splitext(file)[1].lower()
    moved = False

    for folder, extensions in file_types.items():

        if file_extension in extensions:

            destination_folder = os.path.join(folder_path, folder)

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            destination_path = os.path.join(destination_folder, file)

            # Duplicate handling
            if os.path.exists(destination_path):
                name, ext = os.path.splitext(file)
                destination_path = os.path.join(destination_folder, name + "_copy" + ext)

            shutil.move(file_path, destination_path)

            print(f"{file} → {folder}")
            log_file.write(f"{file} moved to {folder}\n")

            moved_files += 1
            moved = True
            break

    if not moved:

        other_folder = os.path.join(folder_path, "Others")

        if not os.path.exists(other_folder):
            os.makedirs(other_folder)

        destination_path = os.path.join(other_folder, file)

        shutil.move(file_path, destination_path)

        print(f"{file} → Others")
        log_file.write(f"{file} moved to Others\n")

        moved_files += 1


print("\n===== SUMMARY =====")
print("Total files scanned:", total_files)
print("Files organized:", moved_files)

log_file.write(f"Total files: {total_files}, Organized: {moved_files}\n")
log_file.close()