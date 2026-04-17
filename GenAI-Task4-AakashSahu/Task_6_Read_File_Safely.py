import os

filename = input("Enter the filename to open: ")

if os.path.exists(filename):
    with open(filename, "r") as file:
        print(f"\nContents of {filename}:")
        print(file.read())
else:
    print("File not found. Please check the filename.")