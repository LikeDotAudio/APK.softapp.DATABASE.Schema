# DATABASE.Schema contracts

## Manifest (`display.json`)

| Field | Value | Kept at |
|---|---|---|
| `id`, `name` | `Database_Schema`, `Database Schema` | `display.json` |
| `tech` | `folder`, so the tile opens this folder | `display.json`; `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py:270` |
| `description` must contain the schema path | | `check.py:86` |
| must not carry `topic`, `kind`, `entry` | | `check.py:81` |
| `name` must not say "migration" | | `check.py:84` |

## Command line

`python3 check.py`: exit 0 = the pointer resolves, exit 1 = drift (`check.py:64`).

## The schema it names

`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql`, checked for exactly these tables (`check.py:22`): `paths`, `audio_files`, `metadata`, `classification`, `spectral_features`, `musicality`, `envelope`. Each is `CREATE TABLE IF NOT EXISTS`.

External standard: MariaDB SQL.

The manifest also sets `icon`, `group: Scanalyzer`, `subGroup: Database`, `class: execution`, `autostart: false`. Its description names `Web_Front/public/api/migrate_*.php` and `alter_db.php` as the owners of migrations. `check.py` finds the monorepo root by `PODS/` plus `.gitmodules` (`check.py:66`) and reports `bad_json` / `config_invalid` for an unreadable manifest (`:25-53`).

## Audit coverage

Read line by line: `check.py`, `display.json`.

Not read: `README.md` and other documentation pages.
