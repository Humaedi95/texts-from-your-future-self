# SPDX-License-Identifier: MIT
"""Texts From Your Future Self — writes one funny text from your future self."""
import os

FUTURE_TEXT = "Hey, it's you from 2036. The plant survived, the hairline didn't, and that 'quick 5-minute call' from today is somehow still going. Stop reheating the same coffee."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FUTURE_TEXT)

if __name__ == "__main__":
    main()
