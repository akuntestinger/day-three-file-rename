"""Day-three status update: a five-minute file rename, still going."""

import os

ENTRY = (
    "Update from day three of your five-minute file rename: 214 things "
    "still point at the old name, including a script that only points "
    "at another script."
)


def main() -> None:
    # Gate: /output/entry.txt, UTF-8, 1-160 characters, one sentence.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
