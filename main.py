"""Print a one-line call on AI stocks versus Bitcoin for the year ahead."""

import os

LINE = (
    "AI stocks will beat Bitcoin over the next 12 months: they sell "
    "the shovels and bank the cash, while Bitcoin sits in a vault "
    "hoping scarcity pays the rent."
)


MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass  # Local run without a writable /output: stdout still carries it.
    print(LINE)


if __name__ == "__main__":
    main()
