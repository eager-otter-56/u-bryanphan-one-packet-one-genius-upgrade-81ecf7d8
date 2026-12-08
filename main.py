#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes the entry sentence to entry.txt."""
import os
import stat

ENTRY = (
    "Slow-fry 6 scallions in oil 10 minutes until crisp and mahogany, "
    "pour the hot scallion oil over the noodles, and the flat broth "
    "suddenly crackles with sweet onion perfume."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only whitespace, one sentence.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry is blank or padded"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    # The upgrade is cong you: scallions slow-fried in oil until crisp.
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "chmod failed"
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
