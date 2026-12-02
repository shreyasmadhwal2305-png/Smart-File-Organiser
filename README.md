# Smart File Organiser

A Python desktop application for scanning, analyzing, organizing, and managing files through a graphical user interface.

## Features

- **Folder Selection:** Choose a folder to analyze.
- **File Scanning:** Scan folders and identify files by name, extension, category, size, and modification date.
- **Storage Overview:** View total file count, storage usage, and category statistics.
- **Duplicate Detection:** Identify duplicate files using SHA-256 hashing.
- **File Health Analysis:** Find large files (over 100 MB) and old files (not modified in the last 180 days).
- **Automatic File Organization:** Move files into category-based folders.
- **CSV Inventory Export:** Generate a CSV report containing scanned file information.
- **Desktop Dashboard:** Use an interactive graphical interface built with Tkinter.

## Technologies Used

- Python
- Tkinter
- pathlib
- os
- shutil
- hashlib
- csv
- datetime

## Project Structure

```text
A.I APPLICATION/
│
├── day40_smart_file_organiser.py
├── day40_smart_file_organiser_backup.py
├── day45_smart_file_organiser_new_backup.py
├── README.md
│
├── DOCUMENTS/
├── REPORTS/
│   └── file_inventory.csv
```

## Requirements

- Python 3.10 or later
- Tkinter (usually included with standard Python installations)

No external Python packages are required for the application's core features.

## How to Run

1. Download or clone the project.
2. Open the project folder in VS Code or a terminal.
3. Run the following command:

```powershell
python day40_smart_file_organiser.py
```

4. The desktop application will open.

## How to Use

1. Click **SELECT FOLDER** to choose a folder.
2. Click **SCAN FOLDER** to analyze its contents.
3. View the storage overview and scanned files.
4. Use **FIND DUPLICATES** to identify duplicate files.
5. Use **ANALYZE FILE HEALTH** to find large and old files.
6. Use **ORGANIZE FILES** to move files into category folders in a separate destination.
7. Click **EXPORT CSV REPORT** to save the inventory report.

## CSV Reports

Inventory reports are saved inside:

```text
REPORTS/file_inventory.csv
```

The report includes file names, paths, extensions, categories, sizes, and modification dates.

## Important Note

The automatic organization feature moves files from the selected source folder to the chosen destination. Always review the source and destination folders before confirming an organization operation.

Duplicate detection identifies matching files but does not automatically delete them.

## Project

**Smart File Intelligence**

Built with Python as a hands-on desktop application project.