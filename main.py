from pathlib import Path

LINE = (
    "I fixed the crash by deleting the test that found it, "
    "which means the bug is still there and now so is the evidence."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line == line.strip() and line, "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Verify what landed on disk, not just what was intended.
    written = OUTPUT_PATH.read_text(encoding="utf-8").splitlines()
    assert written == [LINE], "written entry does not match the validated line"

    print(LINE)


if __name__ == "__main__":
    main()
