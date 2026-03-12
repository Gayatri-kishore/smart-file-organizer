# Smart File Organizer (Python)
A Python automation tool that organizes files in a folder into categorized directories such as Images, Documents, Videos, and Audio based on file extensions.

## Features
- Automatically sorts files into folders
- Supports multiple file categories
- Handles duplicate files safely
- Generates a log file of operations
- Displays summary analytics after execution
- Supports command-line input for folder path

## Technologies Used
- Python
- os module
- shutil module
- datetime module

## How It Works
The script scans a selected directory and checks the file extensions of all files. Based on the extension, it moves the files into predefined folders like Images, Documents, Videos, Audio, etc.

## How to Run
1. Clone the repository
git clone https://github.com/Gayatri-kishore/smart-file-organizer.git
2. Navigate to the project folder
cd smart-file-organizer
3. Run the script
python smart_file_organizer.py
or pass the folder path directly
python smart_file_organizer.py "C:/Users/username/Downloads"

## Example
Before running:

Downloads/
photo.jpg
movie.mp4
notes.pdf

After running:

Downloads/
Images/
photo.jpg
Videos/
movie.mp4
Documents/
notes.pdf

## Author
Gayatri Kishore Kumar
