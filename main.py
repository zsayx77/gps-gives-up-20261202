#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- entry program (stdlib only).

Writes the one line a GPS says out loud at the moment it finally
gives up on you to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
No network, no dependencies.
"""
import os

LINE = "You have reached your destination. I have no idea where that is. Neither do you. We're even."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
