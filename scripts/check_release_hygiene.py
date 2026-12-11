# SPDX-License-Identifier: MIT
"""Read-only release hygiene check. Reports counts and file paths, never matching secret values."""
import io
import re
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def git(*args, input=None):
    return subprocess.run(["git", "-C", str(ROOT), *args], input=input, stdout=subprocess.PIPE, check=True).stdout

PATTERNS = {
    "github_token": rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b",
    "openai_key": rb"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}\b",
    "google_api_key": rb"\bAIza[0-9A-Za-z_-]{35}\b",
    "aws_access_key": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "private_key_header": rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----",
}
TEXT = {".md", ".py", ".csv", ".json", ".ipynb", ".txt", ".yml", ".yaml", ".cff", ".toml", ".ini", ".sh"}
RAW = {".pcap", ".pcapng", ".parquet", ".h5", ".hdf5", ".keras", ".npy", ".zip", ".doc", ".docx", ".xls", ".xlsx", ".pem", ".key", ".p12"}
NPZ_KEYS = {k + ".npy" for k in ("y_val","p_val","y_test","p_test","val_indices","test_indices","split_hash","dataset","model","preset","seed")}

def main():
    # Full checkout, all reachable branches/tags and blob versions.
    objects = git("rev-list", "--objects", "--all").decode("utf-8").splitlines()
    commit_count = int(git("rev-list", "--all", "--count").strip())
    entries = [line.split(" ", 1) for line in objects if " " in line]
    ids = [oid for oid, _ in entries]
    types = git("cat-file","--batch-check=%(objectname) %(objecttype) %(objectsize)", input=("\n".join(ids)+"\n").encode()).decode().splitlines()
    info = {x.split()[0]: x.split()[1:] for x in types}
    # Inspect paths from the entire reachable history, including renamed/reused files.
    changed = git("log","--all","--format=","--name-only","-z").decode("utf-8").split("\0")
    paths = {p.strip("\n") for p in changed if p.strip("\n")}
    bad_paths = sorted(p for p in paths if Path(p).suffix.lower() in RAW or p.startswith("datasets/") or Path(p).name in {".env","credentials.json","kaggle.json"})
    findings = []
    text_count, npz_count, binary_count = 0, 0, 0
    for oid, path in entries:
        typ, size = info[oid]
        if typ != "blob":
            continue
        suf = Path(path).suffix.lower()
        if suf in TEXT or Path(path).name in {".gitignore",".gitattributes","LICENSE"}:
            data = git("cat-file","blob",oid)
            text_count += 1
            for label, pattern in PATTERNS.items():
                if re.search(pattern, data):
                    findings.append((label,path,oid[:12]))
        elif suf == ".npz":
            data = git("cat-file","blob",oid)
            npz_count += 1
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                if set(z.namelist()) != NPZ_KEYS or z.testzip() is not None:
                    findings.append(("unexpected_npz_schema_or_crc",path,oid[:12]))
        else:
            binary_count += 1
    # Commit author/committer e-mails become visible on a public Git repository.
    # Count only; do not expose addresses in output.
    emails = set(git("log","--all","--format=%ae%n%ce").decode().splitlines())
    non_noreply = [e for e in emails if e and not e.lower().endswith("@users.noreply.github.com") and not e.lower().endswith("@noreply.github.com")]
    print(f"Reachable commits: {commit_count}")
    print(f"Unique historical paths: {len(paths)}")
    print(f"Text blobs scanned: {text_count}")
    print(f"Prediction NPZ blobs checked for member names and CRC: {npz_count}")
    print(f"Other binary blobs not content-scanned: {binary_count}")
    print(f"Prohibited data/credential paths: {len(bad_paths)}")
    print(f"High-confidence secret or NPZ schema findings: {len(findings)}")
    print(f"Distinct non-GitHub-noreply commit e-mail addresses requiring review: {len(non_noreply)}")
    for p in bad_paths: print("PATH REVIEW:",p)
    for label,path,oid in findings: print("FINDING:",label,path,oid)
    assert not bad_paths and not findings, "Release hygiene scan flagged material requiring review"
    print("PASS: limited historical path, secret-pattern and NPZ member/CRC checks; manual rights and metadata review still required.")

if __name__ == "__main__":
    main()
