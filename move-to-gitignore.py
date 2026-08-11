import os
import shutil
from pathlib import Path

# 1. Define the patterns to target
IGNORE_PATTERNS = [
    # Terraform files
    ".terraform",
    "*.tfstate",
    "*.tfstate.*",
    "crash.log",
    "crash.*.log",
    # Terraform variable files
    "*.tfvars",
    "*.tfvars.json",
    # Terraform override files
    "override.tf",
    "override.tf.json",
    "*_override.tf",
    "*_override.tf.json",
    # Sensitive files
    "*.pem",
    "*.key",
    # OS files
    ".DS_Store",
    "Thumbs.db",
]

# Destination directory for the actual files
DEST_DIR = Path("ignored_files_backup")


def move_files_and_update_gitignore():
    project_root = Path(".")
    DEST_DIR.mkdir(exist_ok=True)

    moved_files = []

    print("🔍 Searching for matching files...")

    # Find and move matching files
    for pattern in IGNORE_PATTERNS:
        # Skip comment lines if any
        if pattern.startswith("#"):
            continue

        # Search recursively for matching files/directories
        for path in project_root.rglob(pattern):
            # Avoid moving files inside our destination directory or .git folder
            if DEST_DIR in path.parents or ".git" in path.parts:
                continue

            target_path = DEST_DIR / path.name

            try:
                if path.is_dir():
                    shutil.move(str(path), str(target_path))
                else:
                    shutil.move(str(path), str(target_path))
                moved_files.append(str(path))
                print(f"📦 Moved: {path} -> {target_path}")
            except Exception as e:
                print(f"⚠️ Could not move {path}: {e}")

    # Update .gitignore file
    gitignore_path = project_root / ".gitignore"
    formatted_patterns = "\n".join(IGNORE_PATTERNS)

    with gitignore_path.open("a", encoding="utf-8") as f:
        f.write(f"\n# Auto-added ignored patterns\n{formatted_patterns}\n")

    print("\n✅ Finished!")
    print(f"Moved {len(moved_files)} file(s)/folder(s) to '{DEST_DIR}/'.")
    print("Updated '.gitignore' with all rules.")


if __name__ == "__main__":
    move_files_and_update_gitignore()
