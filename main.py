"""One-star review, written by the cat.

Writes the entry text for the make.fun bounty
"One-Star Review Written by the Cat" to entry.txt in the output
directory. The program is deterministic: it always emits the same
single review, byte for byte.
"""

import os

ENTRY = (
    "One star. I sat on his keyboard mid-call and typed his "
    "resignation. HR replied in four minutes. I start Monday."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1 to 130 characters that is not only whitespace. Refuse to
    # emit anything that would fail the gate instead of writing it.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 130 or not text.strip():
        raise SystemExit("entry fails gate: length or whitespace check")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
