# Data_Folder_Cleaner
This project takes a directory path as input and automatically moves files into subfolders based on their extensions.

The main file and version is complete. I've created two branches (main & development). The development branch is where updates and fixes will be performed.

Any new features will need to be created using a feature branch.

## Planned Enhancements
1. **Use** `argparse`: Instead of `input()`, use the `argparse` module to allow the user to specify the directory when running the script (e.g., `python organizer.py --path /path/to/downloads`). This tends to be the standard practice for CLI tools.
2. **Handle Duplicates**: If a file with the same name already exists in the destination folder, the `shutil.move` will raise an error. An enhancement should be done to implement logic to **rename the file** (e.g., append a counter: `file_copy_1.pdf`) to handle this.
3. **Logging**: Add an update to use the built-in `logging` module to record all moves and errors to a separate log file.
