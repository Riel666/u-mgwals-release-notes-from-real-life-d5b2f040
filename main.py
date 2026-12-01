"""One brutally honest changelog line for an everyday habit, 160 characters at most.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "v2.4.1: Fixed the 3 a.m. worry — it now queues politely until morning. Known issue: the chair has silently become a wardrobe."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
