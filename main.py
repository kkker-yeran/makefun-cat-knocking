#!/usr/bin/env python3
import argparse
import os

TEXT = "Your cat did not knock it off. He ran a gravity inspection, confirmed the mug was unfit for the counter, knocked a pen down as a control sample, and filed the report on the floor. He regrets nothing and requests treats."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()
    assert TEXT.isascii(), "text must be ASCII"
    assert "  " not in TEXT, "no double spaces"
    assert "\n" not in TEXT, "one line only"
    assert len(TEXT) <= 280, len(TEXT)
    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
