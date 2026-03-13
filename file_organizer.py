import shutil
from pathlib import Path

def organize_directory(target_path: str) -> None:
    directory = Path(target_path)

    if not directory.exists() or not directory.is_dir():
        print(f"Error: The directory '{target_path}' does not exist.")
        return

    FILE_CATEGORIES = {
        "Images": ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        "Documents": ['.pdf', '.docx', '.txt', '.xlsx', '.csv'],
        "Code": ['.py', '.java', '.js', '.html', '.css'],
        "Archives": ['.zip', '.rar', '.tar', '.gz'],
        "Executables": ['.exe', '.msi', '.apk']
    }

    print(f"Starting organization for: {directory.absolute()}")
    files_moved = 0

    for item in directory.iterdir():
        if item.is_file():
            file_extension = item.suffix.lower()
            moved = False
            for category, extensions in FILE_CATEGORIES.items():
                if file_extension in extensions:
                    category_folder = directory / category
                    category_folder.mkdir(exist_ok=True)

                    target_file_path = category_folder / item.name
                    shutil.move(str(item), str(target_file_path))
                    
                    print(f"Moved: {item.name} -> {category}/")
                    files_moved += 1
                    moved = True
                    break
            
            if not moved and file_extension != '':
                others_folder = directory / "Others"
                others_folder.mkdir(exist_ok=True)
                shutil.move(str(item), str(others_folder / item.name))
                print(f"Moved: {item.name} -> Others/")
                files_moved += 1

    print(f"\nSuccess! {files_moved} files were organized.")

if __name__ == "__main__":
    FOLDER_TO_ORGANIZE = "./my_test_folder" 
    
    organize_directory(FOLDER_TO_ORGANIZE)