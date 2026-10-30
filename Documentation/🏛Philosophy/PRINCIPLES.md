# Principles — DATABASE.Schema

A launcher manifest that points at the Scanalyzer's MariaDB schema. Ecosystem rules: the APK.audio root's `Documentation/🏛Philosophy/`.

| Principle | Kept by |
|---|---|
| **One copy of a schema.** The DDL lives with the stack that runs MariaDB and is baked from there; this repo points, it does not duplicate. | `PODS/POD.database/DATABASE.server.SQL/SRC/schema.scanalyzer.mariadb.sql`; `SRC/tools/apply-schemas.sh` header |
| **Additive by default, destructive only by name.** Every statement is `CREATE TABLE IF NOT EXISTS` (7 tables); the only thing allowed to drop is `init_db.php`. | the schema file; `SCANALYZER.Like.audio/Web_Front/public/api/init_db.php` |
| **A soft app declares itself.** The folder exists to carry `display.json`. | `display.json` |

## Where it falls short
- `entry` names `Database/schema.scanalyzer.mariadb.sql`, which is not in this folder, so `walk_project()` ignores it and opens the folder.
- `kind: "sql"` and `topic` are read by nothing; `subGroup: "Database"` has no stage digits, so the folder files at no pipeline stage.
- The name says "& Migration", but the migrations (`migrate_db.php`, `migrate_paths.php`, `migrate_regions.php`, `alter_db.php`) live in the Scanalyzer's `Web_Front/public/api/`, not with the schema.
