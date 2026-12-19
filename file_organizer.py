
import os
import shutil

# Define source and destination folders
source_folder = "source_images"
destination_folder = "sorted_images"

# Create destination folder if it does not exist
os.makedirs(destination_folder, exist_ok=True)

# Count moved files
moved_count = 0

# Read all files in source folder
for filename in os.listdir(source_folder):

    # Check whether the file is a JPG image
    if filename.lower().endswith(".jpg"):

        source_path = os.path.join(source_folder, filename)

        destination_path = os.path.join(
            destination_folder, filename
        )

        # Move the image
        shutil.move(source_path, destination_path)

        moved_count += 1

        print(filename, "moved successfully!")

print("\nTotal JPG files moved:", moved_count)
print("File organization completed!")
