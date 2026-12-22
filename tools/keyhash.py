#!/usr/bin/env python3
"""Compute and print the SHA-256 hex digest of a file read as raw bytes."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

CHUNK_SIZE = 65536


def sha256_file(path: Path) -> str:
    """Return the lowercase SHA-256 hex digest for the raw bytes of ``path``."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read FILE as raw bytes and print its SHA-256 hex digest."
    )
    parser.add_argument("file", metavar="FILE", help="Path to the file to hash")
    args = parser.parse_args(argv)

    target = Path(args.file)
    try:
        print(sha256_file(target))
    except OSError as exc:
        print(f"Error reading {target}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
