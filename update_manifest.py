"""Regenerate the SHA-256 inventory for published AURA assets."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
files = []
for folder in ("assets", "media/audio", "media/backgrounds", "spectra"):
    for path in (ROOT / folder).rglob("*"):
        if path.is_file():
            files.append(path)
files.append(ROOT / "sample-spectrum.js")

manifest = {
    "version": 1,
    "files": [
        {
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        for path in sorted(files, key=lambda path: path.relative_to(ROOT).as_posix())
    ],
}
(ROOT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"Indexed {len(files)} assets")
