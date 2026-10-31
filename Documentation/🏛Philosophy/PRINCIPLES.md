# Principles — DATABASE.Schema

A launcher manifest that points at the Scanalyzer's MariaDB schema. Ecosystem rules: the APK.audio root's `Documentation/🏛Philosophy/`.

| Principle | Kept by |
|---|---|
| **One copy of a schema.** The DDL lives with its author, the Scanalyzer, and the MariaDB stack COPYs it from there; this repo points, it does not duplicate. | `PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql`; `SRC/tools/apply-schemas.sh` header |
| **Additive by default, destructive only by name.** Every statement is `CREATE TABLE IF NOT EXISTS` (7 tables); the only thing allowed to drop is `init_db.php`. | the schema file; `SCANALYZER.Like.audio/Web_Front/public/api/init_db.php` |
| **A pointer is checked.** The schema it names must exist with the tables the README lists. | `check.py` |
| **A soft app declares itself.** The folder exists to carry `display.json`. | `display.json` |

## Where it falls short
- `subGroup: "Database"` has no stage digits, so the folder files at no pipeline stage.

## Kept by design
- **The tile opens this folder, not the schema.** The Softapps walker opens only a file inside the folder (`declared_entry_file()` in WEB.OsApi), so a one-click link to the schema would need a copy here, and one copy of a schema is the rule above. The `description` and README name the path; `check.py` proves it resolves.
