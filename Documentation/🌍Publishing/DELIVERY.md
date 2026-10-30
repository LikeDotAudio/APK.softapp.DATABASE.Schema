# Delivery — DATABASE.Schema

## Build and test
Nothing to build. The only check is `.apk.scripts/smoke.py` (HEAD on origin) — [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md). No CI workflow.

## Where it lands
- **The manifest** rides with the Softapps tree: into WEB.Frontend-Assets and Storage-Portal on a node (`up-stack.sh WEB.Frontend-Assets`, `up-stack.sh DATABASE.server.SQL` after an edit), and to `https://apk.audio/APK:Softapps/DATABASE/DATABASE.Schema/` through the root repo's `ci.yml` FTPS deploy after a submodule bump.
- **The schema it names** ships from `DATABASE.server.SQL`: baked into its node and PHP images and applied by `apply-schemas.sh` when the MariaDB stack comes up. That is that stack's delivery, not this repo's.

## Not automated
The submodule bump into the APK.audio root; node image rebuilds.

Repository: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Schema.git`
