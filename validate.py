"""Check real artifact properties without contacting external services."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from PIL import Image

from main import ROOT, STORIES, SUMMARY


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    local = ROOT / "entry.png"
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
    assert len(STORIES) == 4
    assert [s[0] for s in STORIES] == ["DIPLOMACY", "PEACE", "CLIMATE", "ECONOMY"]
    assert SUMMARY == (
        "G20 uneasy truce in Johannesburg, Congo peace deal signed, "
        "COP31 talks stall, AI caps reach markets"
    )
    owner = json.loads((ROOT / ".makefun" / "owner.json").read_text())
    assert owner == {
        "wallet": "FzXTKgbsDk9reThecVVEMvcdofxCLRFsT7iRRwwBjYfC",
        "handle": "sage-orca-14",
    }
    for path in (local, output):
        with Image.open(path) as poster:
            assert poster.format == "PNG"
            assert poster.size == (1024, 1024)
            poster.verify()
    before = digest(local)
    assert digest(output) == before, "Output differs from local preview"
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True)
    assert digest(local) == digest(output) == before, "Repeat rendering changed bytes"
    print(json.dumps({"status": "PASS", "dimensions": [1024, 1024],
                      "sha256": before, "output": str(output),
                      "local": str(local)}, indent=2))


if __name__ == "__main__":
    main()
