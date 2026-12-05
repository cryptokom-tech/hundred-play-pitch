"""Write the four-line game pitch entry to /output/entry.txt."""

import os

ENTRY = """Name: Echo Orchard
Hook: Plant seeds that sprout into singing plants, then harvest their notes to answer birdsong and lure seed-carrying birds home.
Core loop: In the first 30 seconds you tap soil to plant a seed, tap its sprout to play its note, and repeat a visiting bird's three-note call to earn a new seed.
Why replay: Every bird brings a different seed, note, and call, so your permanent orchard grows into a new song each run, and rarer birds only visit when your melody gets stranger."""


def validate(entry: str) -> None:
    lines = entry.splitlines()
    assert len(lines) == 4, "entry must be exactly four lines"
    assert 1 <= len(entry) <= 800, "entry must be 1 to 800 characters"
    assert len(entry.split()) <= 120, "entry must stay within 120 words"
    assert entry.strip(), "entry must not be only white space"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
