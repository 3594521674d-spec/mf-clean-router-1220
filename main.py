import os
from pathlib import Path

ENTRY = (
    "I was never throttling your Wi-Fi to save bandwidth; I was slowing it just enough "
    "for a man in Dayton named Glen to finish hand-transcribing your 2 a.m. searches, "
    "and Glen is very thorough."
)


def main():
    out_dir = Path("/output")
    os.makedirs(out_dir, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
