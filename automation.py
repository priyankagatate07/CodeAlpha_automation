import os
import shutil

source = "source_folder"
dest = "new_folder"

os.makedirs(dest, exist_ok=True)

for file in os.listdir(source):
    if file.endswith(".jpg"):
        shutil.move(os.path.join(source, file), os.path.join(dest, file))

print("Done")