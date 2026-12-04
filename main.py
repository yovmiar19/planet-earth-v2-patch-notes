#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes exactly one patch-note line to /output/entry.txt.
Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

ENTRY = "Removed: cookie-consent popups for all species; humans must still click 'Accept all' every time."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
