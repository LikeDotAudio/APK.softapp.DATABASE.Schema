# DATABASE.Schema manual

## Purpose

This folder puts the **Database Schema** tile on the Launch Pad. The tile points to the MariaDB schema of the Scanalyzer. The schema is not in this folder.

## Before you start

- To run the check, you need the APK.audio checkout.
- To apply the schema, you need a MariaDB server and a user.

## Install and start

There is nothing to install.

## Operate

1. Run `python3 check.py` to prove that the pointer is correct.
2. Read the schema file at the path in the tile description.
3. To apply the schema by hand, do the next step.

CAUTION: The command below changes the database. Make sure that the database name is correct.

4. Run `mariadb -h 127.0.0.1 -u apkaudio -p apkaudio < schema.scanalyzer.mariadb.sql`.

The schema file only creates tables that do not exist.

WARNING: The script `init_db.php` in the Scanalyzer drops and recreates tables. Do not run it on a corpus that you want to keep.

## Screen

This repository has no screen. The picture shows the real output of the check.

![Output of python3 check.py](../📸Shots/check-output.png)

## Troubleshooting

| Problem | Cause | Action |
|---|---|---|
| `FAIL ... is missing` | The schema file moved. | Correct the path in `check.py`, `display.json` and the README. |
| `FAIL schema tables ... differ` | The tables changed. | Update the README list and `TABLES`. |
| `FAIL not inside the APK.audio monorepo` | You run a lone clone. | Run the check inside the full checkout. |

## Limits

- The tile opens this folder. It cannot open the schema file.
- Migrations are not part of this repository.
