import os

def rename_images(folder_path):
    extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp']
    files = os.listdir(folder_path)

    count = 1
    for file in files:
        name, ext = os.path.splitext(file)
        if ext.lower() not in extensions:
            continue

        new_name = f"img{count}{ext}"

        old_path = os.path.join(folder_path, file)
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        print(f"Renamed: {file} → {new_name}")
        count += 1

folder = r"#Enter file location" 
rename_images(folder)

