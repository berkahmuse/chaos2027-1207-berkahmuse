"""The 2027 Chaos Forecast Open entry (@berkahmuse).

One forecast line, at most 140 characters, written to /output/entry.txt.
Scene: credit crunch reaches the pawnshop counter, where a wedding ring
stops being a promise and becomes a daily gram price.
Gate check: the line is 128 characters, inside the 140 cap.
"""

from pathlib import Path

LINE = (
    "By late 2027, Surabaya pawnshops will price wedding rings by the gram "
    "at dawn, and brides will ask, 'How much is forever today?'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(len(LINE))
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
