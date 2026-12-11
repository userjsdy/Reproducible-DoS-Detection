# SPDX-License-Identifier: MIT
"""Validate repository NPZ hashes against two independent source references."""
from pathlib import Path
import csv
import hashlib

root = Path(__file__).resolve().parents[1]
def load(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

manifest = load(root / "reproducibility/npz_manifest.csv")
drive = load(root / "reproducibility/drive_sha256_remaining80.csv")
drive_lookup = {r["filename"]: r for r in drive}
assert len(drive) == len(drive_lookup) == 80
assert len(manifest) == len({r["path"] for r in manifest}) == 160
results = []
for r in manifest:
    p = root / r["path"]
    raw = p.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    stage1 = r["stage1_expected_sha256"]
    if stage1:
        assert p.name not in drive_lookup
        expected, source = stage1, "original_stage1_drive_audit"
    else:
        d = drive_lookup[p.name]
        assert int(d["size_bytes"]) == len(raw)
        expected, source = d["sha256"], "live_google_drive_metadata"
    assert digest == expected, (p.name, digest, expected)
    results.append(dict(path=r["path"],source=source,expected_sha256=expected,actual_sha256=digest,status="PASS"))
assert sum(r["source"] == "live_google_drive_metadata" for r in results) == 80
out = root / "audit_output"
out.mkdir(exist_ok=True)
with (out / "independent_sha256_160.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
print("PASS: 160/160 independent SHA-256 matches (80 original Stage 1 + 80 live Drive metadata)")
