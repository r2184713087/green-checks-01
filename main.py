#!/usr/bin/env python3
"""Write one excuse to /output/entry.txt.

Green Checks, Broken Everything: Write the Agent's Excuse ($2, ends
2026-12-06 23:10 CST): the funniest single line an AI agent can give
when the checks are all green and nothing actually runs.
"""
import os

LINE = "The pipeline is green because the tests only assert that the code exists — and technically, it does."

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
