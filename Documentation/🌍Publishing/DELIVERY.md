# Delivery — DATABASE.Schema

## Build and test
Nothing to build. Tested: `python3 check.py` (the schema exists with its seven tables; the manifest carries no inert key; by hand). Deployment check: `.apk.scripts/smoke.py` (HEAD on origin) — [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md). No CI workflow.

## Where it lands
- **The manifest** rides with the Softapps tree: into WEB.Frontend-Assets and Storage-Portal on a node (`up-stack.sh WEB.Frontend-Assets`, `up-stack.sh DATABASE.server.SQL` after an edit), and to `https://apk.audio/APK:Softapps/DATABASE/DATABASE.Schema/` through the root repo's `ci.yml` FTPS deploy after a submodule bump.
- **The schema it names** ships from `DATABASE.server.SQL`: baked into its node and PHP images and applied by `apply-schemas.sh` when the MariaDB stack comes up. That is that stack's delivery, not this repo's.

## Not automated
The submodule bump into the APK.audio root; node image rebuilds.

Repository: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Schema.git`

## Delivered 2026-11-04

From this repository's own commits (the commit message is the record):

- feat(softapp): errors with a way back, and what the app takes in, puts out and lets you control (`1d11d67`)

## Delivered from the 2026-10-30 audit

- **README and architecture page match `display.json`** — "The manifest" now describes no `entry`, `tech: folder` (commit `43b5b2a`) and the real symlink target; the architecture page likewise. The tile stays in the OS launcher under Scanalyzer › Database.
- **Inert `topic` and `kind` dropped**, and the name is "Database Schema" (no "& Migration"); the description says where migrations live (the Scanalyzer's `Web_Front/public/api/`).
- **Pointer check** — `check.py` fails if the schema file moves, its tables change, or the manifest drifts back. Verified: `python3 check.py` → OK, 7 tables.
- **Link the tile to the schema** — Kept by design: the Softapps walker opens only files inside the folder, so a direct link means a copy, against the one-copy rule (PRINCIPLES "Kept by design").
- **Pointer follows the schema to its author** (W07 handoff) — the schema moved to `SCANALYZER.Like.audio/Docker/schema.scanalyzer.mariadb.sql`; `check.py`, `display.json`, README, architecture and principles point there, and the stale "Dockerfile.php copies it" line is gone. Verified: `python3 check.py` OK, 7 tables.
- **Inbound symlink removed upstream** — SCANALYZER.Like.audio dropped `02_DATABASES/DATABASE.Schema` (S01, 2026-10-30); README and architecture updated.

## Releases
- **Released `2.0.0`, tag `v2.0.0`** (2026-11-01, ROAD-3452, the owner's V2) — no SDK pin; every manifest says 2.0.0; GitHub release `v2.0.0`.
