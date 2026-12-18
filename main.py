"""LateAgain: one store-listing line that is also the late excuse itself."""

import os

ENTRY = (
    "LateAgain texts your boss a perfect excuse in one tap — traffic, trains, "
    "heroic pigeons — so you never arrive unexplained. Download: "
    "'A goose sat on my keys.'"
)


def main() -> None:
    # The goose only earns its seat if the whole listing stays within the
    # sponsor's 160-character line; a longer pitch would lose the joke's timing.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "goose" not in ENTRY or "Download" not in ENTRY:
        raise ValueError("entry lost either its punchline or its download close")
    if "\n" in ENTRY:
        raise ValueError("the excuse must stay a single line, goose and all")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
