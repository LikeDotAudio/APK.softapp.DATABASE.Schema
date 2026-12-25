# Architecture — DATABASE.Schema

## What is here
`display.json` (id `Database_Schema`, group `Scanalyzer`, sub-group `Database`) and documentation. The Scanalyzer's `02_DATABASES/` symlinks into this family were removed on 2026-10-30 (SCANALYZER.Like.audio), so nothing reaches this folder by file path.

## What it points at
`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql`:

| Table | One row per |
|---|---|
| `paths` | directory (unique SHA-256 `path_key`) |
| `audio_files` | audio file |
| `metadata`, `classification`, `spectral_features`, `musicality`, `envelope` | audio file, keyed by `file_id` |

**Applied by** `DATABASE.server.SQL/SRC/tools/apply-schemas.sh`, which `DATABASE.server.SQL/Docker/Dockerfile.node` bakes, COPYing the schema from the Scanalyzer as `/opt/apk/schema/20-scanalyzer.mariadb.sql` (Dockerfile.php no longer carries it since LOOSE-schema-union-applier). By hand: `mariadb -h 127.0.0.1 -u apkaudio -p apkaudio < schema.scanalyzer.mariadb.sql`.

**Read and written by** the Scanalyzer's PHP tier: `Web_Front/public/api/{get_peaks,upload_peak,db_status}.php`.

## How the launcher reads it
`walk_project()` in `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py` finds no `entry` and `"tech": "folder"` (commit `43b5b2a`), so the folder opens as itself; it would honour an `entry` only for a file inside the folder. No `topic`, no `kind`. `python3 check.py` proves the schema path in the `description` resolves.
