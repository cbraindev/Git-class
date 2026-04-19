import os
import shutil

#get the list of files in the current directory
files=os.listdir()

for file in files:
    #separate the files name from extension (eg.,'txt' becomes 'txt')
    Filename, extension=os.path.splitext(file)

    #remove the dot fromt the extension (eg.,'.txt' becomes 'txt')
    extension=extension[1:]

    #if the extension is not empty(skips folder) and isnt this script
    if extension and file !="organizer.py":
        #create a folder for that extension if it doesnt exist
        if not os.path.exists(extension):
            os.makedirs(extension)

            #move the file into its new folder
            shutil.move(file,f"{extension}/{file}")
            print(f"moved{file} to {extension}folder")
