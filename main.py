import os
import shutil

# Dictionary to map common file extensions to  desired folder names (this is the core logic for the organization)
categories = {
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tif', '.tiff', '.webp'],
    "Documents": ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
    "Videos": ['.mp4', '.mov', '.avi', '.mkv', '.mpg', '.vob', '.wmv'],
    "Audio": ['.mp3', '.m4a', '.wav', '.wma', 'mid'],
    "Archives": ['.zip', '.rar', '.7z'],
    "Code": ['.py', '.js', '.html', '.css', '.c', '.cpp', '.cs']
    # Add as needed
}

# Define the core function - contains main logic. Takes target directory path as input.
def organize_directory(target_dir):
    # 1. Check if directory exists
    if not os.path.isdir(target_dir):
        print(f"Error: Directory not found at {target_dir}")
        return

    print(f"Starting organization in: {target_dir}")

    # 2. Loop through all items in directory
    for filename in os.listdir(target_dir):
        # Full path of the current file
        file_path = os.path.join(target_dir, filename)

        # Skip directories adn the script itself
        if os.path.isfile(file_path) or filename == "organizer_script.py":
            continue

        # Determine the Category
        # Separate the file name and the extension
        file_name, file_ext = os.path.splitext(filename)
        # Convert extension to lowercase for case-insensitive matching
        file_ext = file_ext.lower()

        # Default category if extension is not found in "categories" dictionary
        destination_folder = "Other"

        # Find the correct category folder
        for folder, extensions in categories.items():
            if file_ext in extensions:
                destination_folder = folder
                break

        # Create the Destination Folder (if it doesn't exist)
        # 3. Create the destination path
        destination_path = os.path.join(target_dir, destination_folder)
        os.makedirs(destination_path, exist_ok=True)

        # Move the File
        # 4. Define the final path
        new_file_path = os.path.join(destination_path, filename)

        # 5. Move the file
        try:
            shutil.move(file_path, new_file_path)
            print(f"Moved: {filename} → {destination_folder}/")
        except shutil.Error as e:
            print(f"Skipping {filename} due to an error: {e}")

# Add User Input and Execution
if __name__ == "__main__":
    # Get the directory path from user
    target_directory = input("Enter the full path of the directory to organize: ")

    # If target directory is empty or user just presses enter, use current working directory
    if not target_directory:
        target_directory = os.getcwd()
        print(f"No path entered. Using current working directory: {target_directory}")

    # Execute organization function
    organize_directory(target_directory)
    print("\nOrganization complete!")