import os
import shutil
import argparse

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", help="Source directory path")
    parser.add_argument("dest", nargs="?", default="dist", help="Destination directory path")
    return parser.parse_args()

def recursive_copy(source_path, dest_path):
    try:
        for item in os.listdir(source_path):
            full_path = os.path.join(source_path, item)
            
            if os.path.isdir(full_path):
                recursive_copy(full_path, dest_path)
            else:
                extension = os.path.splitext(item)[1][1:].lower() or "no_extension"
                target_folder = os.path.join(dest_path, extension)
                
                os.makedirs(target_folder, exist_ok=True)
                shutil.copy2(full_path, os.path.join(target_folder, item))
                print(f"Copied: {item} -> {extension}")
                
    except Exception as e:
        print(f"Error processing {source_path}: {e}")

if __name__ == "__main__":
    args = parse_args()
    if os.path.exists(args.source):
        recursive_copy(args.source, args.dest)
    else:
        print("Source directory does not exist.")