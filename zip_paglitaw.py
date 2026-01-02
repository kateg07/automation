
import os
import shutil
import re



source = r"C:\xampp\htdocs\paglitaw"
zip_path = r"D:\Downloads\paglitaw"

def zip_paglitaw_file():
    if os.path.exists(source + ".zip"):
        os.remove(source + ".zip")  # Remove existing zip if it exists

    shutil.make_archive(zip_path, 'zip', source)
    print(f"Paglitaw folder zipped successfully at {zip_path}.zip!")


zip_paglitaw_file()