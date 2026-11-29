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


def published_bytes(path: Path) -> bytes:
    data = path.read_bytes()
    # Git normalizes the generated JavaScript files to LF when publishing.
    return data.replace(b"\r\n", b"\n") if path.suffix == ".js" else data

manifest = {
    "version": 1,
    "files": [
        {
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": len(published_bytes(path)),
            "sha256": hashlib.sha256(published_bytes(path)).hexdigest(),
        }
        for path in sorted(files, key=lambda path: path.relative_to(ROOT).as_posix())
    ],
}
(ROOT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"Indexed {len(files)} assets")
