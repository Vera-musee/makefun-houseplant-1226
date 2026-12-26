"""Entry for make.fun bounty: My Houseplant Died, One Sentence: Its Funniest Excuse."""

import os

LIMIT = 200
LINE = "You left me with a neighbor who watered me with your leftover gin and tonic; I died as I lived, politely pretending it was rain."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
