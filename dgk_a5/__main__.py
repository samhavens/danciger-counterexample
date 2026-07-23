"""Command-line entry point for the exact DGK A.5 fixture."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from dgk_a5.certificate import dumps_certificate, verify_certificate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", type=Path, help="write the canonical JSON certificate here")
    mode.add_argument("--verify", type=Path, help="recompute and verify an existing certificate")
    args = parser.parse_args(argv)

    if args.verify is not None:
        try:
            certificate = json.loads(args.verify.read_text(encoding="utf-8"))
            errors = verify_certificate(certificate)
        except (OSError, json.JSONDecodeError) as error:
            print(f"verification failed: {error}", file=sys.stderr)
            return 1
        if errors:
            for error in errors:
                print(f"verification failed: {error}", file=sys.stderr)
            return 1
        print(f"verified {args.verify}")
        return 0

    encoded = dumps_certificate()
    if args.output is None:
        sys.stdout.write(encoded)
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    digest = hashlib.sha256(encoded.encode()).hexdigest()
    print(f"wrote {args.output} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
