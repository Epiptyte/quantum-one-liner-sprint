"""Quantum One-Liner Sprint — make.fun entry.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: same line every run.
"""

import os

LINE = "I ran your query in every universe. The answer is no in all of them."


def main() -> None:
    # Gate (RULES.txt): /output/entry.txt, UTF-8, 1-280 chars,
    # not only whitespace. Fail loudly if the line ever breaks it.
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280 gate"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if out_dir.endswith(".txt"):
        out_path = out_dir
    else:
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back verify: the file on disk must be byte-identical to
    # what we intended to write, or fail loudly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch: entry.txt differs from LINE"
    assert len(written.rstrip("\n")) == 68, "entry must be exactly 68 chars"
    print(f"Wrote {len(LINE)}-char entry to {out_path} (verified)")


if __name__ == "__main__":
    main()
