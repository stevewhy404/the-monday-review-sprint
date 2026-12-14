"""Write one funny single-line review of Monday mornings."""

import os

ENTRY = (
    "One star: Monday morning arrived uninvited, ate my weekend, and "
    "booked a meeting about it before the coffee even clocked in."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
