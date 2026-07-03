"""
File Organizer
--------------
Sorts every file in a target folder into subfolders based on file type.
"""

import argparse
import shutil
from pathlib import Path

EXTENSION_MAP = {
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".svg": "Images", ".webp": "Images",
    ".pdf": "PDFs", ".docx": "Documents", ".doc": "Documents",
    ".txt": "Documents", ".md": "Documents",
    ".xlsx": "Spreadsheets", ".csv": "Spreadsheets", ".xls": "Spreadsheets",
    ".mp3": "Audio", ".wav": "Audio", ".flac": "Audio",
    ".mp4": "Video", ".mov": "Video", ".mkv": "Video",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives",
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code",
}


def organize(target_folder: Path, dry_run: bool = False) -> None:
    if not target_folder.exists():
        print(f"Error: '{target_folder}' does not exist.")
        return

    moved_count = 0
    for item in target_folder.iterdir():
        if item.is_dir():
            continue

        extension = item.suffix.lower()
        category = EXTENSION_MAP.get(extension, "Other")
        destination_folder = target_folder / category
        destination_path = destination_folder / item.name

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name} -> {category}/")
        else:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination_path))
            print(f"Moved: {item.name} -> {category}/")

        moved_count += 1

    if moved_count == 0:
        print("No files to organize. Folder is already clean!")
    else:
        verb = "would be moved" if dry_run else "moved"
        print(f"\nDone. {moved_count} file(s) {verb}.")


def main():
    parser = argparse.ArgumentParser(description="Organize a folder by file type.")
    parser.add_argument("folder", type=str, help="Path to the folder you want to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving files")
    args = parser.parse_args()

    organize(Path(args.folder).expanduser(), dry_run=args.dry_run)


if __name__ == "__main__":
    main()                                                                                                                      