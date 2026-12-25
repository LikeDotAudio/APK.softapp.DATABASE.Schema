# Database Schema (`DATABASE.Schema`)

> **Type**: launcher manifest only — no source of its own
> **Points at**: `PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql`
> **Remote**: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Schema.git`

---

## What it is

This repository is two files: this README and `display.json`. It puts **Database Schema** on
the launcher as a pointer to the Scanalyzer's MariaDB schema. The schema itself
is not here, and was never copied here: one copy lives with the Scanalyzer that authors it, and the MariaDB stack COPYs it from there.
The Scanalyzer's `02_DATABASES/` symlinks into this family were removed on 2026-10-30 (SCANALYZER.Like.audio), so nothing reaches this folder by file path.

## The schema it names

`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql` — seven tables behind
the Scanalyzer's cloud corpus of `.PEAK` analyses:

| Table | One row per |
|---|---|
| `paths` | directory (full path interned, unique on a SHA-256 `path_key`) |
| `audio_files` | audio file |
| `metadata`, `classification` (UCS category/subcategory), `spectral_features`, `musicality`, `envelope` | audio file, keyed by `file_id` |

- **Idempotent**: every statement is `CREATE TABLE IF NOT EXISTS`, safe against a live corpus.
- **Authored by** the Scanalyzer (its domain model, beside scan-api), since 2026-10-30.
- **Applied by**: `DATABASE.server.SQL/SRC/tools/apply-schemas.sh`; `DATABASE.server.SQL/Docker/Dockerfile.node`
  COPYs the file from the Scanalyzer as `/opt/apk/schema/20-scanalyzer.mariadb.sql`. By hand:
  `mariadb -h 127.0.0.1 -u apkaudio -p apkaudio < schema.scanalyzer.mariadb.sql`.
- **Read and written by** the Scanalyzer's PHP tier,
  `SCANALYZER.Like.audio/Web_Front/public/api/{get_peaks,upload_peak,db_status}.php`.
- **Reset and migrations** are not in the schema file: `init_db.php` (drops and recreates) and
  `migrate_db.php`, `migrate_paths.php`, `migrate_regions.php`, `alter_db.php` sit beside the
  other endpoints in `Web_Front/public/api/`.

## The manifest

`display.json` is read by `walk_project()` / `place_app()` in
`PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py`. It has no `entry` and declares `"tech": "folder"`, so the
launcher opens this folder itself (commit `43b5b2a`). That walker only opens a file inside the
folder (`declared_entry_file()`), so the tile cannot open the schema directly without a copy
here, which the one-copy rule below forbids; the `description` names the schema's path instead.
There is no `topic` or `kind`: nothing publishes for this tile and the walker does not read
`kind` for a Softapps folder. `subGroup: "Database"` does not start with a digit, so it does not
file the folder at a pipeline stage.

## Check

`python3 check.py` — fails if the schema file moves or its seven tables change from the list above,
or if the manifest regains an inert key or a "Migration" promise.

## Philosophy

- **One copy of a schema.** The DDL lives in the stack that runs MariaDB and is baked into the
  images from there (`apply-schemas.sh` header: "never copied into this folder, so there is one
  copy of each"). This repo points; it does not duplicate.
- **Additive by default, destructive only by name.** The schema file only creates; the one
  thing allowed to drop is `init_db.php` (`schema.scanalyzer.mariadb.sql`, header).
- **A soft app declares itself.** The folder exists to carry `display.json`.

## 📚 Wiki
Principles, architecture and delivery: [Documentation/README.md](Documentation/README.md).

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 1/1 since 2026-10-30 12:51 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->

## Manual, contracts, character, ideas

- [Manual](Documentation/🧩Manual%20and%20Artifacts/MANUAL.md) (Simplified Technical English)
- [Contracts](Documentation/🤝Standards%20and%20Protocols/CONTRACTS.md)
- [Character](Documentation/🏛Philosophy/CHARACTER.md)
- [Development ideas](Documentation/💡Notes%20and%20Ideas/DEVELOPMENT-IDEAS.md)
