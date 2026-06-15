import os
import shutil

# Source and destination folders
source_folder = "source_images"
destination_folder = "destination_images"

# Create destination folder if it does not exist
os.makedirs(destination_folder, exist_ok=True)

# Move all JPG files
for file in os.listdir(source_folder):
    if file.endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)
        shutil.move(source_path, destination_path)

print("All JPG files moved successfully!")