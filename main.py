"""One-line excuse for make.fun's "It Works on My Machine" bounty.

Writes a single line (at most 200 characters) to /output/entry.txt.
"""
import os

LINE = "It works on my machine - the one with the undocumented env var, a cache from March, and a timezone where it's still yesterday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
