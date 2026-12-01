#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth entry: a 1-star review about the ocean moving into the living room."""
from pathlib import Path

ENTRY = "One star. Advertised as 70% ocean views. Did not mention the ocean is currently in the living room."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
