import shutil
import argparse
from pathlib import Path

def move_file(source: Path, dest_folder: Path):
    """
    Moves a file to the destination folder, handling name collisions 
    by appending a counter to the filename if it already exists.
    """
    dest_folder.mkdir(exist_ok=True)
    target_path = dest_folder / source.name
    
    # Collision handling logic
    if target_path.exists():
        stem = source.stem
        suffix = source.suffix
        counter = 1
        while target_path.exists():
            target_path = dest_folder / f"{stem}_{counter}{suffix}"
            counter += 1
            
    shutil.move(str(source), str(target_path))
    print(f"✅ Moved: {source.name} -> {dest_folder.name}/")

def organize_directory(target_path: str) -> None:
    directory = Path(target_path)

    if not directory.exists() or not directory.is_dir():
        print(f"❌ Error: The directory '{target_path}' does not exist.")
        return
    
    FILE_CATEGORIES = {
        "Images": ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'],
        "Documents": ['.pdf', '.docx', '.txt', '.xlsx', '.csv', '.pptx'],
        "Code": ['.py', '.java', '.js', '.ts', '.html', '.css', '.cpp', '.json', '.sql'],
        "Archives": ['.zip', '.rar', '.tar', '.gz', '.7z'],
        "Executables": ['.exe', '.msi', '.apk'],
        "Media": ['.mp3', '.wav', '.mp4', '.mkv', '.mov']
    }

    print(f"🚀 Starting organization in: {directory.absolute()}\n")
    files_moved = 0

    for item in directory.iterdir():
        # Ignore directories and hidden files (starting with '.')
        if item.is_file() and not item.name.startswith('.'):
            file_extension = item.suffix.lower()
            moved = False
            
            for category, extensions in FILE_CATEGORIES.items():
                if file_extension in extensions:
                    move_file(item, directory / category)
                    files_moved += 1
                    moved = True
                    break
            
            # Move unknown file types to 'Others'
            if not moved and file_extension != '':
                move_file(item, directory / "Others")
                files_moved += 1

    print(f"\n✨ Success! {files_moved} files were organized.")

if __name__ == "__main__":
    # Setup Command Line Interface (CLI)
    parser = argparse.ArgumentParser(description="A smart CLI tool to keep your folders organized.")
    parser.add_argument("path", nargs="?", default=".", help="Path to the folder to organize (default: current directory)")
    args = parser.parse_args()
    
    organize_directory(args.path)