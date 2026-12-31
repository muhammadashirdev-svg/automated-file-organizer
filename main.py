
from pathlib import Path
import shutil

files = Path("My_Files")

file_types = {

    ".pdf" : "Documents",
    ".jpg" : "Image",
    ".png" : "Image",
    ".xlsx" : "SpreadSheet",
    ".mp4" : "Video",
    ".mp3" : "Audio"

}

for file in files.iterdir():

    if file.is_file():

        destination = file_types.get(file.suffix)

        if destination:

            destination_name = files/destination
            destination_name.mkdir(exist_ok=True)
            shutil.move(str(file),str(destination_name/file.name))




        