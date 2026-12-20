"""Toddler's One-Line Negotiation — make.fun bounty entry.

Writes one funny line (at most 120 characters) that a toddler says while
negotiating bedtime with a parent: five more minutes, counted slow like
the warning count when the child is in trouble.

Pure standard library, deterministic, no network, no randomness.
"""

import os

LINE = "Five more minutes, but count them slow like when I'm in trouble."

MAX_CHARS = 120


def _validate(line):
    """The gate: UTF-8 text, 1 to 120 characters, one line, not blank."""
    if not isinstance(line, str):
        raise ValueError("line must be str")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d characters, over the 120 limit" % len(line))
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def _write(line):
    """Try MAKEFUN_OUTPUT_DIR, then /output, then out/; first success wins."""
    last_error = None
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("out")
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return path
        except OSError as exc:  # noqa: BLE001 - fall through to next dir
            last_error = exc
    raise OSError("could not write entry.txt to any output dir: %s" % last_error)


def main():
    line = _validate(LINE.strip())
    path = _write(line)
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
