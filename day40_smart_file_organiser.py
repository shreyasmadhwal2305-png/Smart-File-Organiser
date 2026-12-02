# AI APPLICATION
# SMART FILE ORGANISER

# SECTION 1: IMPORT LIBRARIES

import os
import shutil
import hashlib

import csv

from pathlib import Path
from datetime import datetime

import tkinter as tk
from tkinter import ttk, filedialog, messagebox


# SECTION 2: APPLICATION CONFIGURATION

APP_TITLE = "Smart File Organiser"

APP_VERSION = "1.0"

# Supported file categories

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".csv", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"]
}


# SECTION 3: STARTUP MESSAGE

print("=" * 55)
print("       SMART FILE ORGANISER")
print("=" * 55)

print(f"Application: {APP_TITLE}")
print(f"Version: {APP_VERSION}")
print(f"Categories configured: {len(FILE_CATEGORIES)}")

print("\nApplication setup successful!")


# SECTION 4: FILE CLASSIFICATION ENGINE

def get_file_category(file_path):

    file_extension = Path(file_path).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():

        if file_extension in extensions:
            return category

    return "Others"


# SECTION 5: FILE SIZE FORMATTER

def format_file_size(size_in_bytes):

    if size_in_bytes < 1024:
        return f"{size_in_bytes} Bytes"

    elif size_in_bytes < 1024 ** 2:
        return f"{size_in_bytes / 1024:.2f} KB"

    elif size_in_bytes < 1024 ** 3:
        return f"{size_in_bytes / (1024 ** 2):.2f} MB"

    else:
        return f"{size_in_bytes / (1024 ** 3):.2f} GB"


# SECTION 6: TEST FILE CLASSIFICATION

print("\nFILE CLASSIFICATION TEST")
print("-" * 40)

test_files = [
    "photo.png",
    "report.pdf",
    "movie.mp4",
    "music.mp3",
    "backup.zip",
    "script.py",
    "notes.xyz"
]

for file in test_files:

    category = get_file_category(file)

    print(f"{file:<20} -> {category}")


# Test file size formatting

print("\nFILE SIZE FORMAT TEST")
print("-" * 40)

print(format_file_size(500))
print(format_file_size(2048))
print(format_file_size(5242880))
print(format_file_size(2147483648))


# SECTION 7: FILE SCANNER

def scan_folder(folder_path):

    scanned_files = []

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return scanned_files

    print("\nScanning folder...")
    print("-" * 40)

    for file_path in folder.rglob("*"):

        if file_path.is_file():

            try:
                file_size = file_path.stat().st_size

                file_info = {
                    "name": file_path.name,
                    "path": str(file_path),
                    "extension": file_path.suffix.lower(),
                    "category": get_file_category(file_path),
                    "size": file_size,
                    "modified": datetime.fromtimestamp(
                        file_path.stat().st_mtime
                    ).strftime("%Y-%m-%d %H:%M:%S")
                }

                scanned_files.append(file_info)

            except (PermissionError, OSError) as error:
                print(f"Could not access: {file_path}")
                print(f"Reason: {error}")

    print(f"Files scanned successfully: {len(scanned_files)}")

    return scanned_files


# SECTION 8: TEST THE FILE SCANNER

print("\nFILE SCANNER TEST")
print("=" * 55)

test_folder = input("Enter a folder path to scan: ").strip()

scanned_files = scan_folder(test_folder)

if scanned_files:

    print("\nSCANNED FILE DETAILS")
    print("-" * 75)

    for file_info in scanned_files[:10]:

        print(f"Name: {file_info['name']}")
        print(f"Category: {file_info['category']}")
        print(f"Size: {format_file_size(file_info['size'])}")
        print(f"Modified: {file_info['modified']}")
        print("-" * 75)

    if len(scanned_files) > 10:
        print(f"...and {len(scanned_files) - 10} more files.")

else:
    print("No files found or folder could not be scanned.")


# SECTION 9: STORAGE ANALYTICS

def generate_storage_report(scanned_files):

    if not scanned_files:
        print("No file data available for analysis.")
        return

    total_files = len(scanned_files)

    total_size = sum(
        file["size"] for file in scanned_files
    )

    category_counts = {}
    category_sizes = {}

    for file in scanned_files:

        category = file["category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

        category_sizes[category] = (
            category_sizes.get(category, 0) + file["size"]
        )

    print("\n" + "=" * 55)
    print("             STORAGE ANALYTICS REPORT")
    print("=" * 55)

    print(f"Total files: {total_files}")
    print(f"Total storage: {format_file_size(total_size)}")

    print("\nCATEGORY BREAKDOWN")
    print("-" * 55)

    for category, count in category_counts.items():

        size = category_sizes[category]

        print(f"\nCategory: {category}")
        print(f"Number of files: {count}")
        print(f"Storage used: {format_file_size(size)}")

    # Find the five largest files

    largest_files = sorted(
        scanned_files,
        key=lambda file: file["size"],
        reverse=True
    )[:5]

    print("\nTOP 5 LARGEST FILES")
    print("-" * 55)

    for index, file in enumerate(largest_files, start=1):

        print(
            f"{index}. {file['name']} - "
            f"{format_file_size(file['size'])}"
        )


# SECTION 10: TEST STORAGE ANALYTICS

print("\nSTORAGE ANALYTICS TEST")

generate_storage_report(scanned_files)


# SECTION 11: FILE HASHING

def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    try:

        with open(file_path, "rb") as file:

            while True:

                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (PermissionError, OSError) as error:

        print(f"Could not hash file: {file_path}")
        print(f"Reason: {error}")

        return None


# SECTION 12: DUPLICATE FILE DETECTOR

def find_duplicate_files(scanned_files):

    hash_groups = {}

    for file in scanned_files:

        file_hash = calculate_file_hash(file["path"])

        if file_hash is None:
            continue

        if file_hash not in hash_groups:
            hash_groups[file_hash] = []

        hash_groups[file_hash].append(file)

    duplicate_groups = [
        files
        for files in hash_groups.values()
        if len(files) > 1
    ]

    print("\n" + "=" * 55)
    print("             DUPLICATE FILE REPORT")
    print("=" * 55)

    if not duplicate_groups:

        print("No duplicate files found.")

    else:

        for group_number, group in enumerate(
            duplicate_groups, start=1
        ):

            print(f"\nDuplicate Group {group_number}")

            for file in group:

                print(f"Name: {file['name']}")
                print(f"Path: {file['path']}")

            print("-" * 55)

    return duplicate_groups


# SECTION 13: TEST DUPLICATE DETECTION

print("\nDUPLICATE DETECTION TEST")

duplicate_groups = find_duplicate_files(scanned_files)


# SECTION 14: FILE HEALTH ANALYZER

def analyze_file_health(scanned_files):

    large_files = []
    old_files = []

    current_time = datetime.now().timestamp()

    # Files larger than 100 MB
    LARGE_FILE_LIMIT = 100 * 1024 * 1024

    # Files not modified in the last 180 days
    OLD_FILE_LIMIT = 180 * 24 * 60 * 60

    for file in scanned_files:

        file_path = Path(file["path"])

        try:

            modified_time = file_path.stat().st_mtime

            file_age = current_time - modified_time

            if file["size"] > LARGE_FILE_LIMIT:
                large_files.append(file)

            if file_age > OLD_FILE_LIMIT:
                old_files.append(file)

        except (PermissionError, OSError):
            continue

    print("\n" + "=" * 55)
    print("              FILE HEALTH REPORT")
    print("=" * 55)

    # Display large files

    print("\nLARGE FILES (Above 100 MB)")
    print("-" * 55)

    if large_files:

        for file in large_files:

            print(
                f"{file['name']} - "
                f"{format_file_size(file['size'])}"
            )

    else:
        print("No large files found.")

    # Display old files

    print("\nOLD FILES (Not modified in 180 days)")
    print("-" * 55)

    if old_files:

        for file in old_files:

            print(f"Name: {file['name']}")
            print(f"Last modified: {file['modified']}")

    else:
        print("No old files found.")

    return large_files, old_files


# SECTION 15: TEST FILE HEALTH ANALYZER

print("\nFILE HEALTH ANALYSIS TEST")

large_files, old_files = analyze_file_health(scanned_files)


# SECTION 16: AUTOMATIC FILE ORGANIZER

def organize_files(scanned_files, destination_folder):

    destination = Path(destination_folder)

    print("\n" + "=" * 55)
    print("             AUTOMATIC FILE ORGANIZER")
    print("=" * 55)

    organized_count = 0

    for file in scanned_files:

        source_path = Path(file["path"])

        category = file["category"]

        category_folder = destination / category

        try:

            category_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            destination_path = category_folder / source_path.name

            # Prevent overwriting existing files

            counter = 1

            while destination_path.exists():

                new_name = (
                    f"{source_path.stem}_{counter}"
                    f"{source_path.suffix}"
                )

                destination_path = category_folder / new_name

                counter += 1

            shutil.move(
                str(source_path),
                str(destination_path)
            )

            organized_count += 1

            print(f"Organized: {source_path.name} -> {category}")

        except (PermissionError, OSError, shutil.Error) as error:

            print(f"Could not organize: {source_path.name}")
            print(f"Reason: {error}")

    print("\nOrganization completed!")
    print(f"Files organized: {organized_count}")


# SECTION 17: ORGANIZER TEST

print("\nORGANIZER FUNCTION READY")
print("Files can now be organized by category.")


# SECTION 18: SAFE ORGANIZER TEST

print("\nSAFE ORGANIZER TEST")

test_folder = Path("test_files")

test_destination = Path("test_output")

test_scanned_files = scan_folder(test_folder)

if test_scanned_files:

    organize_files(
        test_scanned_files,
        test_destination
    )

    print("\nTEST ORGANIZATION COMPLETE!")

else:

    print("No test files found.")


# SECTION 19: CSV INVENTORY REPORT

def save_inventory_report(scanned_files):

    reports_folder = Path("REPORTS")

    reports_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = reports_folder / "file_inventory.csv"

    try:

        with open(
            report_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            fieldnames = [
                "name",
                "path",
                "extension",
                "category",
                "size",
                "modified"
            ]

            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(scanned_files)

        print("\n" + "=" * 55)
        print("             INVENTORY REPORT")
        print("=" * 55)

        print(f"Report saved successfully!")
        print(f"Location: {report_path.resolve()}")
        print(f"Records exported: {len(scanned_files)}")

    except (PermissionError, OSError) as error:

        print(f"Could not save report: {error}")


# SECTION 20: TEST CSV REPORT

print("\nCSV INVENTORY REPORT TEST")

save_inventory_report(scanned_files)


# SECTION 21: CREATE DESKTOP APPLICATION WINDOW

# Create the main window

root = tk.Tk()


# Window configuration

root.title("Smart File Organiser")

root.geometry("1300x900")

root.minsize(900, 600)

root.configure(bg="#F3F5F9")


# Main heading

title_label = tk.Label(
    root,
    text="SMART FILE ORGANISER",
    font=("Arial", 18, "bold"),
    bg="#F3F5F9",
    fg="#1E293B"
)

title_label.pack(pady=(5, 2))


# Subtitle

subtitle_label = tk.Label(
    root,
    text="Your Personal File Management & Analytics Dashboard",
    font=("Arial", 11),
    bg="#F3F5F9",
    fg="#64748B"
)

subtitle_label.pack(pady=(0, 5))


# Welcome message

welcome_label = tk.Label(
    root,
    text="Welcome! Select a folder to begin managing your files.",
    font=("Arial", 11),
    bg="#FFFFFF",
    fg="#334155",
    padx=10,
    pady=10
)

welcome_label.pack(
    fill="x",
    padx=40,
    pady=5
)

button_frame = tk.Frame(
    root,
    bg="#F3F5F9"
)

button_frame.pack(
    pady=5
)

# SECTION 22: FOLDER SELECTION

selected_folder = tk.StringVar()


def select_folder():

    folder_path = filedialog.askdirectory(
        title="Select a Folder to Analyze"
    )

    if folder_path:

        selected_folder.set(folder_path)

        folder_label.config(
            text=f"Selected Folder: {folder_path}"
        )


# Folder selection button

select_button = tk.Button(
    button_frame,
    text="SELECT FOLDER",
    font=("Arial", 10, "bold"),
    bg="#2563EB",
    fg="white",
    padx=12,
    pady=5,
    command=select_folder
)

select_button.grid(
    row=0,
    column=0,
    padx=8,
    pady=5,
    sticky="ew"
)


# Display selected folder

folder_label = tk.Label(
    root,
    text="No folder selected",
    font=("Arial", 10),
    bg="#F3F5F9",
    fg="#475569",
    wraplength=950
)

folder_label.pack(pady=4)


# SECTION 23: GUI FOLDER SCANNER

scanned_files = []


def scan_selected_folder():

    global scanned_files

    folder_path = selected_folder.get()

    if not folder_path:

        messagebox.showwarning(
            "No Folder Selected",
            "Please select a folder first."
        )

        return

    scanned_files = scan_folder(folder_path)

    update_dashboard()

        # Clear old table entries
    for item in file_table.get_children():
        file_table.delete(item)

    # Insert newly scanned files
    for file in scanned_files:
        file_table.insert(
            "",
            "end",
            values=(
                file["name"],
                file["category"],
                format_file_size(file["size"]),
                file["modified"]
            )
        )

    if scanned_files:

        messagebox.showinfo(
            "Scan Complete",
            f"Successfully scanned {len(scanned_files)} files!"
        )

        scan_status_label.config(
            text=f"Scan Complete: {len(scanned_files)} files found",
            fg="#15803D"
        )

    else:

        messagebox.showinfo(
            "Scan Complete",
            "No files were found in the selected folder."
        )

        scan_status_label.config(
            text="No files found.",
            fg="#DC2626"
        )


# Scan button

scan_button = tk.Button(
    button_frame,
    text="SCAN FOLDER",
    font=("Arial", 10, "bold"),
    bg="#16A34A",
    fg="white",
    padx=12,
    pady=5,
    command=scan_selected_folder
)

scan_button.grid(
    row=0,
    column=1,
    padx=8,
    pady=5,
    sticky="ew"
)

def show_duplicates():

    if not scanned_files:
        messagebox.showwarning(
            "No Files Scanned",
            "Please scan a folder first."
        )
        return

    duplicate_groups = find_duplicate_files(scanned_files)

    if not duplicate_groups:
        messagebox.showinfo(
            "Duplicate Detection",
            "No duplicate files found!"
        )
        return

    duplicate_window = tk.Toplevel(root)
    duplicate_window.title("Duplicate Files")
    duplicate_window.geometry("1000x600")

    heading = tk.Label(
        duplicate_window,
        text="DUPLICATE FILES DETECTED",
        font=("Arial", 18, "bold")
    )
    heading.pack(pady=15)

    duplicate_columns = ("group", "name", "path")

    duplicate_table = ttk.Treeview(
        duplicate_window,
        columns=duplicate_columns,
        show="headings",
        height=20
    )

    duplicate_table.heading("group", text="GROUP")
    duplicate_table.heading("name", text="FILE NAME")
    duplicate_table.heading("path", text="FILE LOCATION")

    duplicate_table.column("group", width=100)
    duplicate_table.column("name", width=250)
    duplicate_table.column("path", width=600)

    duplicate_table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    for group_number, group in enumerate(
        duplicate_groups, start=1
    ):
        for file in group:
            duplicate_table.insert(
                "",
                "end",
                values=(
                    group_number,
                    file["name"],
                    file["path"]
                )
            )

# FILE HEALTH ANALYSIS GUI

def show_file_health():

    if not scanned_files:
        messagebox.showwarning(
            "No Files Scanned",
            "Please scan a folder first."
        )
        return

    large_files, old_files = analyze_file_health(scanned_files)

    health_window = tk.Toplevel(root)
    health_window.title("File Health Analysis")
    health_window.geometry("1100x650")

    heading = tk.Label(
        health_window,
        text="FILE HEALTH ANALYSIS",
        font=("Arial", 18, "bold")
    )
    heading.pack(pady=15)

    health_columns = ("type", "name", "size", "modified")

    health_table = ttk.Treeview(
        health_window,
        columns=health_columns,
        show="headings",
        height=20
    )

    health_table.heading("type", text="FILE STATUS")
    health_table.heading("name", text="FILE NAME")
    health_table.heading("size", text="FILE SIZE")
    health_table.heading("modified", text="LAST MODIFIED")

    health_table.column("type", width=180)
    health_table.column("name", width=300)
    health_table.column("size", width=150)
    health_table.column("modified", width=250)

    health_table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    for file in large_files:
        health_table.insert(
            "",
            "end",
            values=(
                "Large File",
                file["name"],
                format_file_size(file["size"]),
                file["modified"]
            )
        )

    for file in old_files:
        health_table.insert(
            "",
            "end",
            values=(
                "Old File",
                file["name"],
                format_file_size(file["size"]),
                file["modified"]
            )
        )

    if not large_files and not old_files:
        messagebox.showinfo(
            "File Health",
            "No large or old files found."
        )

# FILE ORGANIZATION GUI

def show_organize_files():

    if not scanned_files:
        messagebox.showwarning(
            "No Files Scanned",
            "Please scan a folder first."
        )
        return

    destination_folder = filedialog.askdirectory(
        title="Select Destination Folder"
    )

    if not destination_folder:
        return

    source = Path(selected_folder.get()).resolve()
    destination = Path(destination_folder).resolve()

    if (
        source == destination
        or source in destination.parents
        or destination in source.parents
    ):
        messagebox.showwarning(
            "Invalid Destination",
            "Please select a separate destination folder."
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Organization",
        "Files will be MOVED into category folders "
        "inside the selected destination.\n\n"
        "Do you want to continue?"
    )

    if not confirm:
        return

    organize_files(scanned_files, destination_folder)

    messagebox.showinfo(
        "Organization Complete",
        "File organization process has finished."
    )

    scan_selected_folder()

def export_inventory_report():

    if not scanned_files:
        messagebox.showwarning(
            "No Files",
            "Please scan a folder before exporting the report."
        )
        return

    save_inventory_report(scanned_files)

    messagebox.showinfo(
        "Export Complete",
        "Your inventory report has been saved successfully!\n\n"
        "Location: REPORTS/file_inventory.csv"
    )

duplicate_button = tk.Button(
    button_frame,
    text="FIND DUPLICATES",
    font=("Arial", 10, "bold"),
    bg="#7C3AED",
    fg="white",
    padx=12,
    pady=5,
    command=show_duplicates
)

duplicate_button.grid(
    row=0,
    column=2,
    padx=8,
    pady=5,
    sticky="ew"
)

health_button = tk.Button(
    button_frame,
    text="ANALYZE FILE HEALTH",
    font=("Arial", 10, "bold"),
    bg="#EA580C",
    fg="white",
    padx=12,
    pady=5,
    command=show_file_health
)

health_button.grid(
    row=1,
    column=0,
    padx=8,
    pady=5,
    sticky="ew"
)

organize_button = tk.Button(
    button_frame,
    text="ORGANIZE FILES",
    font=("Arial", 10, "bold"),
    bg="#0F766E",
    fg="white",
    padx=12,
    pady=5,
    command=show_organize_files
)

organize_button.grid(
    row=1,
    column=1,
    padx=8,
    pady=5,
    sticky="ew"
)

export_button = tk.Button(
    button_frame,
    text="EXPORT CSV REPORT",
    font=("Arial", 10, "bold"),
    bg="#2563EB",
    fg="white",
    padx=12,
    pady=5,
    command=export_inventory_report
)

export_button.grid(
    row=1,
    column=2,
    padx=8,
    pady=5,
    sticky="ew"
)

# Scan status

scan_status_label = tk.Label(
    root,
    text="Waiting for folder scan...",
    font=("Arial", 11),
    bg="#F3F5F9",
    fg="#64748B"
)

scan_status_label.pack(pady=4)


# SECTION 24: STORAGE STATISTICS DASHBOARD

stats_frame = tk.LabelFrame(
    root,
    text="STORAGE OVERVIEW",
    font=("Arial", 11, "bold"),
    bg="#FFFFFF",
    fg="#1E293B",
    padx=10,
    pady=5
)

stats_frame.pack(
    fill="x",
    padx=40,
    pady=4
)


# Total files display

total_files_label = tk.Label(
    stats_frame,
    text="Total Files: 0",
    font=("Arial", 14, "bold"),
    bg="#FFFFFF",
    fg="#2563EB"
)

total_files_label.pack(side="left", padx=20, pady=4)


# Total storage display

total_storage_label = tk.Label(
    stats_frame,
    text="Total Storage: 0 Bytes",
    font=("Arial", 14, "bold"),
    bg="#FFFFFF",
    fg="#16A34A"
)

total_storage_label.pack(side="left", padx=20, pady=4)


# Category display

category_label = tk.Label(
    stats_frame,
    text="Categories: Not analyzed",
    font=("Arial", 11),
    bg="#FFFFFF",
    fg="#475569",
    wraplength=950,
    justify="left"
)

category_label.pack(side="left", padx=20, pady=4)

# FILE EXPLORER TABLE

table_title = tk.Label(
    root,
    text="SCANNED FILES",
    font=("Arial", 14, "bold"),
    bg="#F3F5F9",
    fg="#1E293B"
)
table_title.pack(pady=10)

file_table_frame = tk.Frame(
    root,
    bg="#FFFFFF"
)
file_table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=5
)

columns = ("name", "category", "size", "modified")

file_table = ttk.Treeview(
    file_table_frame,
    columns=columns,
    show="headings",
    height=25
)

file_table.heading("name", text="FILE NAME")
file_table.heading("category", text="CATEGORY")
file_table.heading("size", text="SIZE")
file_table.heading("modified", text="LAST MODIFIED")

file_table.column("name", width=350)
file_table.column("category", width=150)
file_table.column("size", width=120)
file_table.column("modified", width=200)

file_table.pack(
    side="left",
    fill="both",
    expand=True
)

table_scrollbar = ttk.Scrollbar(
    file_table_frame,
    orient="vertical",
    command=file_table.yview
)

file_table.configure(
    yscrollcommand=table_scrollbar.set
)

table_scrollbar.pack(side="right", fill="y")

# Update dashboard function

def update_dashboard():

    if not scanned_files:
        return

    total_files = len(scanned_files)

    total_size = sum(
        file["size"] for file in scanned_files
    )

    category_counts = {}

    for file in scanned_files:

        category = file["category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    total_files_label.config(
        text=f"Total Files: {total_files}"
    )

    total_storage_label.config(
        text=f"Total Storage: {format_file_size(total_size)}"
    )

    category_text = " | ".join(
        f"{category}: {count}"
        for category, count in category_counts.items()
    )

    category_label.config(
        text=f"Categories: {category_text}"
    )


# Start the application

# DUPLICATE FILES GUI

root.mainloop()