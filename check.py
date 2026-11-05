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


def bad_manifest(path, err):
    """A display.json that does not parse, as a plain problem with the fix —
    not a traceback. Uses the bench's error catalogue
    (apkaudio_contracts.problems) when it is importable; a short message when
    it is not, since this check must run with nothing installed."""
    if isinstance(err, json.JSONDecodeError):
        detail = f"{path}: line {err.lineno}, column {err.colno}: {err.msg}"
        code = "bad_json"
        own = [f"Open {path.name} at line {err.lineno}, column {err.colno} (a missing comma, "
               "a trailing comma or an unquoted key is the usual cause) and fix it, then rerun."]
    else:
        detail = f"{path}: {err.strerror or err}"
        code = "config_invalid"
        own = [f"Check {path} exists and is readable, then rerun."]
    try:
        from apkaudio_contracts.problems import problem, problem_text
    except ImportError:
        # Not installed: a checkout carries the same package in contracts/python
        # (as MANAGER.Docktor/SRC/manager/paths.py finds it).
        checkout = next((q / "contracts" / "python" for q in HERE.parents
                         if (q / "contracts" / "python" / "apkaudio_contracts").is_dir()), None)
        if checkout is None:
            return f"{detail}\n  Fix: {own[0]}"
        sys.path.insert(0, str(checkout))
        try:
            from apkaudio_contracts.problems import problem, problem_text
        except ImportError:
            return f"{detail}\n  Fix: {own[0]}"
    return problem_text(problem(code, detail=detail, subject=path.name, fix=own))


def read_manifest(path):
    """(manifest, None), or (None, the problem text) when it cannot be read."""
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (json.JSONDecodeError, OSError) as err:
        return None, bad_manifest(path, err)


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
    manifest, bad = read_manifest(HERE / "display.json")
    if bad is not None:
        failures.append(bad)
        manifest = {}
    for key in ("topic", "kind", "entry"):
        if key in manifest:
            failures.append(f"display.json carries `{key}`, which nothing here reads")
    if "migration" in manifest.get("name", "").lower():
        failures.append("display.json name promises migrations; they live in the Scanalyzer")
    if manifest and SCHEMA.split("/", 1)[1] not in manifest.get("description", ""):
        failures.append("display.json description no longer names the schema path")
    for failure in failures:
        print("FAIL", failure)
    if failures:
        return 1
    print(f"OK the pointer resolves: {len(TABLES)} tables in {SCHEMA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
