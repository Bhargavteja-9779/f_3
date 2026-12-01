#!/usr/bin/env python3
"""Download every dataset and verify SHA-256 checksums (C.6). Raw data go to data/raw/ (git-ignored)."""
import hashlib, sys, tarfile, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FILES = [
    # (relative path, url, sha256)
    ("g2f/G2F.zip", "https://zenodo.org/records/6366736/files/G2F.zip?download=1",
     "e73c5d0f6153d8d68fbe2ad136b7fabf5b6c81e586247c9d366d8f7aecfed84f"),
    ("cran/SoyNAM_1.6.1.tar.gz", "https://cran.r-project.org/src/contrib/Archive/SoyNAM/SoyNAM_1.6.1.tar.gz",
     "7118616fb6b10748f89b4bcd221863062b9198b8006135d2060105ee3385f7b5"),
]

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def main():
    ok = True
    for rel, url, digest in FILES:
        p = RAW / rel; p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or sha256(p) != digest:
            print(f"downloading {url}")
            try:
                urllib.request.urlretrieve(url, p)
            except Exception as e:
                print(f"HUMAN BLOCKER: cannot download {url} ({e}); upload the file to {p}"); ok = False; continue
        got = sha256(p)
        if got != digest:
            print(f"CHECKSUM MISMATCH {rel}: {got}"); ok = False; continue
        print(f"ok {rel}")
        if rel.endswith(".zip") and not (p.parent / "G2F" / "YP1P2.csv").exists():
            zipfile.ZipFile(p).extractall(p.parent)
        if rel.endswith(".tar.gz") and not (p.parent / "SoyNAM").exists():
            tarfile.open(p).extractall(p.parent, filter="data")
    if ok:  # build processed arrays used by run_all.py (data/processed/*.npz, not in Git)
        from gxecp.data import g2f, soynam
        g2f.build(); soynam.build(); print("processed arrays built")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
