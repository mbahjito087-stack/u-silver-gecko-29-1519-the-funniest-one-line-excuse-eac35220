"""Write a one-line excuse for falling asleep in a meeting."""

from pathlib import Path


LINE = (
    "Sorry — I nodded so hard in agreement that my eyelids "
    "seconded the motion, and I woke up having passed it unanimously."
)


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    if primary.parent.is_dir():
        return primary
    return Path("output/entry.txt")


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"line is {len(LINE)} characters"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
