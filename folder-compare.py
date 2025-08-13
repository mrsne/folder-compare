# -*- coding: utf-8 -*-
import os

folder1 = r"C:\folder1"
folder2 = r"D:\folder2"

def get_all_filenames(folder):
    all_filenames = set()
    for root, dirs, files in os.walk(folder):
        for name in files:
            all_filenames.add(name)
    return all_filenames

files1 = get_all_filenames(folder1)
files2 = get_all_filenames(folder2)

only_in_folder1 = files1 - files2
only_in_folder2 = files2 - files1

print("Files only in folder1:")
for f in sorted(only_in_folder1):
    print(f"  - {f}")

print("\nFiles only in folder2:")
for f in sorted(only_in_folder2):
    print(f"  - {f}")
