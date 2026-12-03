import os
import sys

LINE = "Sorry, I fixed the bug at 03:14 in the wrong repository, and the fix is already live in production."

def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        sys.exit("line outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
