# 🔍 Architecture audit — DATABASE.Schema (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
A launcher tile, "Database Schema & Migration", that points at the Scanalyzer's MariaDB schema; it holds no schema. Two files: `display.json` and `README.md` (plus the wiki). Everything was read.

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| DATABASE.server.SQL | names `PODS/POD.database/DATABASE.server.SQL/SRC/schema.scanalyzer.mariadb.sql` in prose only (`README.md`, `display.json` `description`) | pointer (the schema's owner) |
| SCANALYZER.Like.audio | reaches this folder through its symlink `02_DATABASES/DATABASE.Schema -> ../../../DATABASE/DATABASE.Schema` | Customer (the coupling is the parent's) |
| WEB.OsApi walker | reads `display.json` | Conformist |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 3 | no file reference out; the schema is deliberately not copied |
| Boundary Integrity | 3 | nothing to adapt |
| Duplication Control | 3 | "one copy of a schema" is the stated and kept rule |
| Testing & Contracts | 3 | `check.py` proves the pointer resolves (delivered) |
| Change management | 3 | README matches the manifest; no inert keys (delivered) |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good: a pointer, not a copy.** The DDL stays with the stack that applies it (`README.md` "Philosophy": one copy of a schema).
Delivered items were removed from this page; see [🌍Publishing/DELIVERY.md](../%F0%9F%8C%8DPublishing/DELIVERY.md#delivered-from-the-2026-10-30-audit).
