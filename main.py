#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun bounty u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes exactly one line: the sentence a mom repeats most often, at most
200 characters. Pure Python standard library only. Deterministic, no
network, no randomness.
"""

import os
import sys

LINE = "UDAH SHOLAT BELUM? ADZAN MAGHRIB SUDAH BUNYI — SHOLAT DULU BARU MAKAN, SAYUR LODEH DI MEJA JANGAN SAMPAI DINGIN, IBU PANASIN TIGA KALI."
# Arc: the all-caps evening check (the ritual) -> the priority flip (God
# first, then food) -> the exact dinner-table detail (sayur lodeh, reheated
# three times — the guilt trip only this mom can make). One breath, one
# recurring moment: Maghrib, every evening, in her own words.
# Trim check: delete "IBU PANASIN TIGA KALI" and the line is just a prayer
# reminder any mom could say; the count IS the mom.

MAX_CHARS = 200


def check_line(line):
    """Gate: return True only if the line is a valid one-line entry."""
    return check_line_reason(line) is None


def check_line_reason(line):
    """Gate with reason: return None if valid, else a human-readable reason."""
    if not line or not line.strip():
        return "empty or whitespace-only"
    if len(line) > MAX_CHARS:
        return "over 200 chars (%d)" % len(line)
    if "\n" in line or "\r" in line:
        return "contains a line break"
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        return "contains a link"
    return None


def selftest():
    """Determinism self-test: write LINE to two temp files, compare bytes.

    Proves the output is byte-identical across two real writes instead of
    comparing a constant with itself.
    """
    import tempfile
    paths = []
    for _ in range(2):
        fd, path = tempfile.mkstemp(prefix="momline-", suffix=".txt")
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        paths.append(path)
    try:
        with open(paths[0], "rb") as a, open(paths[1], "rb") as b:
            same = a.read() == b.read()
        print("selftest: two writes byte-identical: " + ("yes" if same else "no"))
        return 0 if same else 1
    finally:
        for path in paths:
            try:
                os.unlink(path)
            except OSError:
                pass


def main(argv):
    if "--selftest" in argv:
        return selftest()

    if "--check" in argv:
        print("line: " + LINE)
        print("chars: " + str(len(LINE)))
        print("valid: " + ("yes" if check_line(LINE) else "no"))
        return 0 if check_line(LINE) else 1

    if not check_line(LINE):
        print("error: line failed gate check: %s" % check_line_reason(LINE),
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
