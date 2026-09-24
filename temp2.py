import os
import sys

def search_java_files(folder_path):
    for root, _, files in os.walk(folder_path):
        for filename in files:
            if filename.endswith(".java"):
                file_path = os.path.join(root, filename)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    if "UEW" in content:
                        print(file_path)

                except (UnicodeDecodeError, OSError):
                    pass


search_java_files(r"C:\Actros\Projects\m0122 - Hyper Nazareth - Road 75")
