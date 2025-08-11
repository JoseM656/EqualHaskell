import os
import sys

def verify_files(file1_path, file2_path):
    """
    Verify that both files exist and are readable.
    
    Args:
        file1_path (str): Path to first file.
        file2_path (str): Path to second file.
    
    Returns:
        tuple: (abs_file1, abs_file2) as absolute paths.
    
    Raises:
        SystemExit: If any file is missing or unreadable.
    """
    abs_file1 = os.path.abspath(file1_path)
    abs_file2 = os.path.abspath(file2_path)

    for file_path in (abs_file1, abs_file2):
        if not os.path.exists(file_path):
            print(f"[ERROR] File not found: {file_path}")
            sys.exit(2)
        if not os.path.isfile(file_path):
            print(f"[ERROR] Path is not a file: {file_path}")
            sys.exit(2)
        if not os.access(file_path, os.R_OK):
            print(f"[ERROR] No read permission: {file_path}")
            sys.exit(2)

    return abs_file1, abs_file2


def read_file_content(file_path):
    """
    Read the content of a file and return it as a string.
    
    Args:
        file_path (str): Path to the file.
    
    Returns:
        str: File content.
    
    Raises:
        SystemExit: If file cannot be read.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"[ERROR] Failed to read {file_path}: {e}")
        sys.exit(2)
