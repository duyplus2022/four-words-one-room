"""Four Words, One Room - Make.fun entry.

Writes the approved one-line entry to entry.txt inside the directory
given by the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os

ENTRY = 'With my manager beside me, the fire inspector asked who tests the shutoff valve. "Oh, we skip that one, it leaks."'


def main():
    # Default to /output when the runner does not provide a directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
