import os
import shutil

# Get all items in the folder
items = os.listdir()

for item in items:
    # This check ensures we only look at FILES, not FOLDERS
    if os.path.isfile(item) and item != "organizer.py":
        filename, extension = os.path.splitext(item)
        extension = extension[1:].lower() # .lower() makes it handle .JPG and .jpg the same

        if extension:
            if not os.path.exists(extension):
                os.makedirs(extension)
            
            shutil.move(item, f"{extension}/{item}")
            print(f"Successfully organized: {item}")