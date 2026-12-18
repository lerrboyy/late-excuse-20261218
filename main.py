#!/usr/bin/env python3
"""Write the one-line late-to-work excuse to entry.txt in the output dir."""

import os
import tempfile

LINE = (
    "Sorry I'm late - my toddler hid both my shoes in the rice cooker, "
    "and I found them when breakfast started smelling like sneakers."
)


def check_gate(line: str) -> None:
    """Fail loudly before writing if the line would break the bounty gate."""
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert all(32 <= ord(ch) <= 126 for ch in line), "line must be printable ASCII"
    assert line.endswith("."), "line must end with a full stop"


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise

    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    check_gate(written.rstrip("\n"))
    print(LINE)


if __name__ == "__main__":
    main()
