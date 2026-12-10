"""Four Words, One Room entry.

Writes one line of direct speech said out loud in a room and
immediately regretted, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic.
"""

import os

LINE = "'Congrats on the baby!' - to my boss's wife. Who isn't pregnant. The whole room heard it."


def main() -> None:
    # Gate guard: the entry must be 1-140 characters, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
