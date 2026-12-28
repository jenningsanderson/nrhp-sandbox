# nrhp-sandbox

- `site/` single Montana MapLibre map; replaces only matched NRHP buildings with 3D models, lazy-loaded by viewport.
- `models/<state>/<county_slug>/index.yaml` + `models-by-gers/<GERS_ID>.gltf` — county index is source of truth for all metadata/status (schema: `models/INDEX_SCHEMA.md`). Montana 741 publishable refs / 757 models, Oregon 1,145 / 1,410, Florida 997 queued metadata-only, no models yet.
- `models/<state>/manifest-web.json` generated from county indexes (`pipeline/county_index.py manifest`), publishable only.
- `pipeline/` scripts incl. bespoke manual sculpting scripts + `county_index.py` validator.
- `conflation/` NRHP<->GERS/OSM matching docs and progress.

GitHub Pages serves the Vite build. The map reads viewport model blobs
from the GeoParquet published to S3; see [publishing](pipeline/PUBLISHING.md)
for deployment and access requirements.

## Optional: reset git history (owner only, destructive)

History contains superseded duplicate models; resetting shrinks the repo.
Anyone with a clone must re-clone afterwards.

```bash
git add -A && git commit -m "County-index restructure" || true
git checkout --orphan fresh
git add -A
git commit -m "NRHP 3D: county-index models (history reset)"
git branch -D main && git branch -m main
git push -f origin main
git reflog expire --expire=now --all && git gc --prune=now --aggressive
```
