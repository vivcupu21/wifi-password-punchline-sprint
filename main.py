#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no network, no I/O
beyond the single output file, deterministic output.
"""

import os

JOKE = "Our Wi-Fi password is taped under the router, so our network is protected by furniture."


def main():
    # Gate self-check (mirrors the house gate in competition.yaml):
    # entry.txt must be UTF-8 text of 1 to 140 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    text = JOKE
    assert 1 <= len(text) <= 140, "joke outside 1-140 char gate: %d" % len(text)
    assert text.strip(), "joke is only whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the joke, byte for byte.
    # The house tie-break favours the smaller text, so no byte is wasted.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
