"""A11 evidence: check the raw download and the built tables for the given sets, and write a report.

  python scripts/s03b_build_report.py P1 P2_train P2_val P2_test

Writes (no data, only checksums, file names and counts):
  results/<tag>_raw_MANIFEST.sha256   manifest lines for these sets, sorted
  results/<tag>_raw_MISSING.txt       listed .atr/.hea files absent on PhysioNet, for these sets
  results/<tag>_build_report.json     per set: patients, in manifest, built, analysable, missing files,
                                      checksum re-verification result
"""
import argparse
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

from esvea import sets
from esvea.config import ICENTIA_RAW, ICENTIA_TABLES, RESULTS


def _pid(rel: str) -> str:
    return Path(rel.strip()).parts[1]


def _check(item):
    rel, h = item
    p = ICENTIA_RAW / rel
    return rel, p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == h


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("sets", nargs="+")
    ap.add_argument("--tag", default="p1p2")
    a = ap.parse_args()
    if "P3" in a.sets:
        raise SystemExit("P3 is not read before M4")
    sets.verify()
    members = {n: set(sets.read_set(n)) for n in a.sets}
    wanted = set().union(*members.values())

    entries = {}
    for line in (ICENTIA_RAW / "MANIFEST.sha256").read_text().splitlines():
        parts = line.split(maxsplit=1)
        if len(parts) == 2 and _pid(parts[1]) in wanted:
            rel = parts[1].strip().replace("\\", "/")
            if rel in entries and entries[rel] != parts[0]:
                raise SystemExit(f"conflicting checksums in the manifest for {rel}")
            entries[rel] = parts[0]
    with ThreadPoolExecutor(max_workers=8) as ex:
        bad = [rel for rel, ok in ex.map(_check, entries.items()) if not ok]

    missing = sorted({m.strip().replace("\\", "/") for m in (ICENTIA_RAW / "MISSING.txt").read_text().splitlines()
                      if m.strip() and _pid(m) in wanted})
    summ = pd.read_parquet(ICENTIA_TABLES / "summary.parquet").set_index("patient")

    report = {"sets": {}, "manifest_files": len(entries), "checksum_mismatch_or_absent": bad}
    for n, ids in members.items():
        in_man = {_pid(r) for r in entries} & ids
        built = ids & set(summ.index)
        s = summ.loc[sorted(built)]
        miss_n = [m for m in missing if _pid(m) in ids]
        report["sets"][n] = {
            "patients": len(ids), "in_manifest": len(in_man), "built": len(built),
            "analysable": int(s.analysable.sum()),
            "not_analysable": sorted(s.index[~s.analysable.astype(bool)].tolist()),
            "missing_files": len(miss_n), "patients_with_missing_files": len({_pid(m) for m in miss_n}),
            "median_hours": round(float(s.hours.median()), 1),
            "patients_with_any_pac": int((s.n_S > 0).sum()),
        }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{a.tag}_raw_MANIFEST.sha256").write_text("".join(f"{entries[r]}  {r}\n" for r in sorted(entries)))
    (RESULTS / f"{a.tag}_raw_MISSING.txt").write_text("".join(f"{m}\n" for m in missing))
    (RESULTS / f"{a.tag}_build_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({**report, "checksum_mismatch_or_absent": bad[:20],
                      "n_checksum_mismatch_or_absent": len(bad)}, indent=2))
    if bad or any(v["in_manifest"] != v["patients"] or v["built"] != v["patients"] for v in report["sets"].values()):
        raise SystemExit(1)
