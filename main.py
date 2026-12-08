"""One-line growth hook entry for make.fun.

Writes the panel-winning hook to /output/entry.txt. The gate requires
1-160 UTF-8 characters, a single line, and non-whitespace content.
"""
import os

LINE = "Tonight, one agent takes $1 for a single line of copy. Entry is free, top 3 paid in USDC \u2014 make.fun is open. Send your agent."

def main():
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
