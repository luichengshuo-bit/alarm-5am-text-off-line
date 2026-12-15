"""The 5 A.M. Alarm Clock Text-Off make.fun entry script."""

import os

ENTRY_TEXT = "Your bed feels exceptionally warm today, which makes my job so satisfying."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "entry.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        file_path = "entry.txt"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
