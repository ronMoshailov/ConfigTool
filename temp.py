import os

path = r"R:\Actros\Projects\Maatz"

for root, dirs, files in os.walk(path):
    if "PhaseEv.java" in files:
        full_path = os.path.join(root, "PhaseEv.java")
        print(full_path)

