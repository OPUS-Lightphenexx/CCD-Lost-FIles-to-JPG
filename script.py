import os

# Specify the folder containing your files
folder_path = "F:\LOST.DIR"

# Loop through all the files in the folder
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    # Check if it's a file (not a directory)
    if os.path.isfile(file_path):
        # Rename the file by adding .jpg to the filename
        new_filename = filename + '.jpg'
        new_file_path = os.path.join(folder_path, new_filename)

        # Rename the file
        os.rename(file_path, new_file_path)

        print(f'Renamed {filename} to {new_filename}')