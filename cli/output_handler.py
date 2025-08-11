import os
import sys
from datetime import datetime

def show_summary(output_text, log_file):
    """
    Show a brief summary of the comparison in the console.
    
    Args:
        output_text (str): The full comparison result.
        log_file (str): Path to the saved log file.
    """
    # Contamos las líneas que contengan 'DIFF', 'Difference', o similar
    diff_count = sum(
        1 for line in output_text.splitlines() 
        if line.strip() and not line.startswith("---")
    )

    print(f"[OK] Comparasion completed.")
    print(f"[Differences found]: {diff_count}")


def save_log(output_text, reference_file):
    """
    Save the output text to a log file in the same directory as reference_file.
    
    Args:
        output_text (str): The text to save.
        reference_file (str): Path to the first file being compared.
    
    Returns:
        str: Path to the saved log file.
    """
    # Determine log file path
    dir_path = os.path.dirname(os.path.abspath(reference_file))
    log_file = os.path.join(dir_path, "equalhaskell_log.txt")

    # Add timestamp to log
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = (
        f"--- EqualHaskell Log ---\n"
        f"Date: {timestamp}\n"
        f"{output_text}\n"
        f"--- End of Log ---\n\n"
    )

    try:
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
        return log_file
    except Exception as e:
        print(f"[ERROR] Could not save log to {log_file}: {e}")
        sys.exit(2)
