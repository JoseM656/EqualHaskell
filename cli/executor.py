import subprocess
import sys
import os

def run_comparison(file1_path, file2_path, binary_path="./compareText"):
    """
    Run the Haskell comparison binary with two file paths.
    
    Args:
        file1_path (str): Absolute path to first file.
        file2_path (str): Absolute path to second file.
        binary_path (str): Path to Haskell compiled binary (default ./compareText).
    
    Returns:
        str: Output from the Haskell program.
    
    Raises:
        SystemExit: If execution fails.
    """
    # Ensure binary exists
    if not os.path.isfile(binary_path):
        print(f"[ERROR] Haskell binary not found: {binary_path}")
        sys.exit(2)

    try:
        # Execute the binary
        result = subprocess.run(
            [binary_path, file1_path, file2_path],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()

    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Haskell process failed with code {e.returncode}")
        if e.stdout:
            print("[Haskell stdout]:")
            print(e.stdout.strip())
        if e.stderr:
            print("[Haskell stderr]:")
            print(e.stderr.strip())
        sys.exit(2)

    except Exception as e:
        print(f"[ERROR] Failed to execute Haskell binary: {e}")
        sys.exit(2)
