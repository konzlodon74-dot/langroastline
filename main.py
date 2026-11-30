# One-Line Language Roast entry for u-kiencx-one-line-language-roast-2f3f1500
import os
import sys

LINE = "JavaScript: three ways to declare a variable, zero ways to know what 'this' is until runtime gaslights you."

def main():
    line = LINE
    assert "\n" not in line, "must be a single line"
    assert 1 <= len(line) <= 160, f"length {len(line)} out of 1-160"
    assert line.strip(), "must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(line.encode("utf-8"))
    print(len(line))

if __name__ == "__main__":
    main()
