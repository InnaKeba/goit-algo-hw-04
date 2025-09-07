#Task1: Рекурсивне копіювання та сортування файлів
import os
import shutil
import argparse

#Парсинг аргументів командного рядка
def parse_arguments():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів за розширенням.")
    parser.add_argument("source_dir", help="Шлях до вихідної директорії")
    parser.add_argument("dest_dir", nargs="?", default="dist", help="Шлях до директорії призначення (за замовчуванням: dist)")
    return parser.parse_args()

# Рекурсивне читання файлів з директорії та копіювання
def process_directory(source_path, dest_path):
    try:
        for entry in os.listdir(source_path):
            full_path = os.path.join(source_path, entry)

            if os.path.isdir(full_path):
                process_directory(full_path, dest_path)

            elif os.path.isfile(full_path):
                ext = os.path.splitext(entry)[1].lower().strip(".")
                ext_dir = os.path.join(dest_path, ext if ext else "no_extension")
                os.makedirs(ext_dir, exist_ok=True)
                shutil.copy2(full_path, os.path.join(ext_dir, entry))

    except Exception as e:
        print(f"Помилка при обробці '{source_path}': {e}")

def main():
    args = parse_arguments()

    source = os.path.abspath(args.source_dir)
    destination = os.path.abspath(args.dest_dir)

    if not os.path.exists(source):
        print(f"Вихідна директорія не існує: {source}")
        return

    os.makedirs(destination, exist_ok=True)
    process_directory(source, destination)
    print(f"Файли успішно скопійовано та розсортовано в '{destination}'")
    
if __name__ == "__main__":
    main()