import os
import shutil

# This script organizes files in a specific folder by their extension
# Useful for administrative tasks in offices like 'La Province'

def organize_my_office(folder_path):
    # Mapping extensions to folders
    file_mapping = {
        "PDF_Documents": [".pdf"],
        "Word_Files": [".docx", ".doc"],
        "Excel_Sheets": [".xlsx", ".xls", ".csv"],
        "Images": [".jpg", ".png", ".jpeg"]
    }

    if not os.path.exists(folder_path):
        print("Path not found!")
        return

    for filename in os.listdir(folder_path):
        file_ext = os.path.splitext(filename)[1].lower()
        
        for folder_name, extensions in file_mapping.items():
            if file_ext in extensions:
                dest_folder = os.path.join(folder_path, folder_name)
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(os.path.join(folder_path, filename), os.path.join(dest_folder, filename))
                print(f"Moved: {filename} to {folder_name}")

if __name__ == "__main__":
    # Example path - can be changed to any administrative folder
    target = "./my_documents" 
    print("Starting organization...")
    # organize_my_office(target)
