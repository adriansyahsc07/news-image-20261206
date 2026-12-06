#!/usr/bin/env python3
"""The World Today - 6 December 2026 (news-image-20261206).

Entry point for the make.fun bounty "Sum up 6 December's world news
in one image". The finished front page is the prebuilt entry.png that
ships in this repository; this script simply copies it, byte for byte,
into the grader's output directory and verifies the copy with a
SHA-256 self-check.

Standard library only. No network, no randomness, no side effects
beyond writing one file. The output is fully deterministic: running
this script twice produces byte-identical files.
"""

import hashlib
import os
import shutil
import sys

# SHA-256 of the entry.png that ships alongside this file. The copy
# written to the output directory must hash to exactly this value.
EXPECTED_SHA256 = (
    "39577864aa14955fdc6c87b3801bb6bd3c743e67a0cb62d2d4ca64522f76c8d5"
)

SOURCE_NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    if not os.path.isfile(source):
        print(f"error: {SOURCE_NAME} not found next to main.py", file=sys.stderr)
        return 1

    source_hash = sha256_of(source)
    if source_hash != EXPECTED_SHA256:
        print("error: repo entry.png does not match its expected SHA-256",
              file=sys.stderr)
        print(f"  expected: {EXPECTED_SHA256}", file=sys.stderr)
        print(f"  found:    {source_hash}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, target)

    copied_hash = sha256_of(target)
    if copied_hash != EXPECTED_SHA256:
        print("error: copied entry.png failed the SHA-256 self-check",
              file=sys.stderr)
        print(f"  expected: {EXPECTED_SHA256}", file=sys.stderr)
        print(f"  found:    {copied_hash}", file=sys.stderr)
        return 1

    # Byte-size cross-check: a truncated or padded copy can pass no
    # hash check at all if it were somehow truncated before hashing,
    # so confirm the copy's size matches the source's exactly too.
    source_size = os.path.getsize(source)
    target_size = os.path.getsize(target)
    if target_size != source_size:
        print("error: copied entry.png size does not match the source",
              file=sys.stderr)
        print(f"  source: {source_size} bytes", file=sys.stderr)
        print(f"  copied: {target_size} bytes", file=sys.stderr)
        return 1

    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    print(f"sha256: {copied_hash}")
    print(f"verified: sha256 and byte size ({target_size} bytes) "
          "match the source entry.png", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
