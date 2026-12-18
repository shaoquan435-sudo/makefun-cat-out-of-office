import os

LINE = (
    "Out of office: no thumbs, no replies — urgent matters will be "
    "stared at, then pushed off the desk."
)


def main() -> None:
    # The bounty caps the line at 200 characters; fail loudly rather than
    # hand in an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
