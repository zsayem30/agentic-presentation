#!/usr/bin/env python3
"""Compatibility wrapper for `agentic-presentation validate`."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from agentic_presentation.cli import main


if __name__ == "__main__":
    args = ["validate"]
    old = sys.argv[1:]
    if "--config" in old:
        idx = old.index("--config")
        if idx + 1 < len(old):
            args.append(old[idx + 1])
            del old[idx : idx + 2]
    else:
        args.append("visualizer.config.json")
    args.extend(old)
    raise SystemExit(main(args))
