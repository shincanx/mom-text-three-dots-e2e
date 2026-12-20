"""Write the one-liner entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

TEXT = "I can see the three dots, sweetie. Take your time choosing not to answer your mother."


def main() -> None:
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(TEXT)


if __name__ == "__main__":
    main()
