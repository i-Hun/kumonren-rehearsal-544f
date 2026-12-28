"""NOTICE names each pinned dependency with its version."""

import sys
from pathlib import Path

notice = Path("NOTICE").read_text()
missing = [
    line.replace("==", " ")
    for line in Path("requirements.txt").read_text().split()
    if f"- {line.replace('==', ' ')} " not in notice
]
if missing:
    sys.exit(f"NOTICE does not list: {', '.join(missing)}")
