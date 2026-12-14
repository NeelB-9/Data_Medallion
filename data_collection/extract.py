import os
import zipfile
import time

time.sleep(5)
project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
zip_path = os.path.join(project_path, "bronze", "dwnld", "ipl_male_json.zip")
extract_path = os.path.join(project_path, "bronze", "extract")

with zipfile.ZipFile(zip_path, "r") as zip_file:
    zip_file.extractall(extract_path)


print("Extraction completed!")