"""Bitcoin Price Call entry: copy entry.txt to the output directory.

Reads the forecast text shipped beside this script, checks it against
the competition gate (UTF-8, 1-280 characters, not only whitespace),
and writes it byte-for-byte to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_NAME = "entry.txt"
MAX_CHARS = 280


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / ENTRY_NAME

    data = source.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("gate failed: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"gate failed: entry is {len(text)} chars, need 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    written = target.read_bytes()
    if hashlib.sha256(written).hexdigest() != digest:
        print("sha check failed: output differs from entry.txt",
              file=sys.stderr)
        return 1
    written.decode("utf-8")  # output must stay valid UTF-8 text
    print(f"wrote {target} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
