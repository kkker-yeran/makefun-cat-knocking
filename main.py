#!/usr/bin/env python3
"""The Cat's Excuse (max 280 chars)."""
import argparse, os
from pathlib import Path
TEXT = 'I did not knock it off. I conducted a gravity inspection; the mug failed. Frankly, leaving breakable things at paw height in my house was your first mistake. The floor sends its regards.'
def main():
    p = argparse.ArgumentParser(description="Write the entry text.")
    p.add_argument("--output", default="/output/entry.txt")
    args = p.parse_args()
    assert TEXT and TEXT == TEXT.strip() and "  " not in TEXT
    assert TEXT.isascii() and len(TEXT) <= 280, len(TEXT)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(TEXT)
if __name__ == "__main__":
    main()
