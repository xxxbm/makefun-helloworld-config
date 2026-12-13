"""Excuse for a 400-line config to print hello world. Writes entry.txt."""
from pathlib import Path

LINE = (
    "Four hundred lines isn't overkill — hello world deserves a load "
    "balancer, three feature flags, and someone else to blame at 3 a.m."
)
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
