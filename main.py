"""The alarm clock confesses, in one line, to /output/entry.txt."""

import pathlib

CONFESSION = (
    "Sorry \u2014 I hit snooze on myself, dreamed I was heroically "
    "beeping at 7:00, and woke up unemployed at 8:47."
)


def main() -> None:
    target = pathlib.Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CONFESSION, encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    main()
