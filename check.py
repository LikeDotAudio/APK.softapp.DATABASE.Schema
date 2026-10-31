#!/usr/bin/env python3
# Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
# MIT Licence. Full text in LICENSE at the root.
"""Does this pointer still point at something?

    python3 check.py      exit 0 = fine, 1 = the pointer or the manifest drifted

1. The schema the README and display.json name exists where they say,
   PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql, and
   still declares the seven CREATE TABLE IF NOT EXISTS tables the README lists.
2. display.json has no key the 2026-10-30 audit found inert (`topic`, `kind`,
   an `entry` outside this folder), and its name does not promise migrations.
Needs the APK.audio monorepo checkout. No dependencies.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SCHEMA = "PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql"
TABLES = {"paths", "audio_files", "metadata", "classification", "spectral_features", "musicality", "envelope"}


def main():
    failures = []
    root = next((p for p in HERE.parents if (p / "PODS").is_dir() and (p / ".gitmodules").is_file()), None)
    if root is None:
        print("FAIL not inside the APK.audio monorepo")
        return 1
    schema = root / SCHEMA
    if not schema.is_file():
        failures.append(f"{SCHEMA} is missing — the pointer points at nothing")
    else:
        found = set(re.findall(r"CREATE TABLE IF NOT EXISTS\s+`?(\w+)`?", schema.read_text(encoding="utf-8")))
        if found != TABLES:
            failures.append(f"schema tables {sorted(found)} differ from the README's {sorted(TABLES)}")
    manifest = json.loads((HERE / "display.json").read_text(encoding="utf-8"))
    for key in ("topic", "kind", "entry"):
        if key in manifest:
            failures.append(f"display.json carries `{key}`, which nothing here reads")
    if "migration" in manifest.get("name", "").lower():
        failures.append("display.json name promises migrations; they live in the Scanalyzer")
    if SCHEMA.split("/", 1)[1] not in manifest.get("description", ""):
        failures.append("display.json description no longer names the schema path")
    for failure in failures:
        print("FAIL", failure)
    if failures:
        return 1
    print(f"OK the pointer resolves: {len(TABLES)} tables in {SCHEMA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
