import os
import sys
import shutil
from pathlib import Path
from generate_page import generate_page, generate_pages_recursive

static_path = "./static"
public_path = "./docs"

def copy_static_to_public(src_dir, dst_dir):
    src = Path(src_dir)
    dst = Path(dst_dir)

    if not dst.exists():
        os.mkdir(dst)

    # 1) Clean destination
    if dst.exists():
        print(f"🧹 Removing existing destination: {dst.resolve()}")
        shutil.rmtree(dst)

    # 2) Recreate destination root
    print(f"📁 Creating destination: {dst.resolve()}")
    dst.mkdir(parents=True, exist_ok=True)

    # 3) Recursive copy
    for name in os.listdir(src):
        src_path = src / name
        dst_path = dst / name

        if src_path.is_dir():
            print(f"📂 Creating directory: {dst_path}")
            dst_path.mkdir(parents=True, exist_ok=True)
            copy_static_to_public(src_path, dst_path)
        elif src_path.is_file():
            print(f"📄 Copying file: {src_path} -> {dst_path}")
            # copy2 preserves mtime, etc.
            shutil.copy(src_path, dst_path)
        else:
            # Skip symlinks or special files; customize if needed
            copy_static_to_public(src_path, dst_path)

    print("✅ Static assets copied successfully.")

def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_static_to_public(static_path, public_path)
    generate_pages_recursive("content", "template.html", "docs", basepath)

if __name__ == "__main__":
    main()