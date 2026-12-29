# nrhp-sandbox — NRHP buildings, hand-built 3D models, GeoParquet map

Goal: *okay* 3D models of buildings on the National Register of Historic
Places, linked **Overture GERS ID ↔ NRHP ref ↔ 3D model**, on an accurate
map where ordinary buildings stay quiet extrusions and NRHP buildings stand
out as identifiable models. Buildings only for now; structures, sites,
objects, and district-contributing buildings are later phases.

NRHP is canonical for what a building is (nomination text + photos);
Overture roots it in place and gets the size right (footprint, height,
GERS). Every synthesized attribute carries provenance/evidence. Uncertainty
is labeled, never smoothed over.

## Status (2026-12-28, counts move as churn pushes land)

| State | Entries | Finished | Held | Queued | Publishable refs |
|---|---|---|---|---|---|
| Montana | 888 | 819 | 69 | 0 | 826 |
| Oregon | 1,410 | 1,145 | 265 | 0 | 1,145 |
| Florida | 997 | 0 | 0 | 997 | 0 |

Counts are summed from the `counts:` headers of
`models/<state>/<county>/index.yaml`. They change whenever a churn batch
pushes; the county indexes, not this table, are authoritative.

- **Lewis and Clark County, Montana is done** for matched buildings:
  55 entries, 49 finished, 6 held, 0 queued. The held six need
  rematch/footprint work, not sculpting. Five unmatched structures
  (bridges) are out of building scope.
- **Held** = model exists but is excluded from the published parquet, with a machine-readable `heldReason` (wrong/merged/
  oversize footprint, demolished, complex unidentifiable, …). Held work is
  rematch/footprint-splitting, not re-sculpting.
- **Florida is not commissioned** for manual models: 997 queued,
  metadata-only county indexes, no model files. Do not start it (or any
  new state) without the owner picking it.

## Layout

```
models/<state>/<county_slug>/index.yaml          # source of truth (see models/INDEX_SCHEMA.md)
models/<state>/<county_slug>/<NRHP_REF>/sculpt.py   # bespoke hand-built script (code, in git)
models/<state>/<county_slug>/<NRHP_REF>/README.md   # front matter generated from index.yaml
models/<state>/<county_slug>/models-by-gers/<GERS_ID>.gltf   # only copy of each model (not in git)
models/model-anchors.json                        # verified sculpt-origin anchors
models/nrhp_buildings.parquet                    # generated locally; published copy is on S3
site/                                            # Vite + TypeScript map
pipeline/                                        # matching, sculpting, parquet, publishing
conflation/                                      # NRHP↔GERS/OSM matching docs, queues, progress
```

One model file per GERS ID, in its primary county; shared-GERS entries
carry multiple `nrhpRefs`. The county `index.yaml` is the complete census
for that county — finished, held, queued, and unmatched records — with
match evidence, candidates, provenance, materials links, status, bytes,
and sha256 per entry.

There is **no web manifest** (removed 2026-12-28, no backwards
compatibility, no fallbacks): the published GeoParquet is the only
catalog — dots, search, extrusion exclusion, and model blobs all come
from it. Pipeline/churn agents must not regenerate `manifest-web.json`.

## County pipeline (unit of work is always a county)

Full draft skill: `pipeline/SKILL-DRAFT.md`. Summary:

**Phase 1 — match → `index.yaml` (the matching report).** Census all NRHP
records in the county; bounds = envelope of NRHP points/polygons expanded
by 1 km; fetch Overture buildings intersecting the bounds from the
**latest** Overture release (discover via `stac.overturemaps.org` at run
start, record the version; actually fetch it and re-verify GERS — cached
older geometry is not latest; never use the OSM Overpass API). Score
candidates (point-in-footprint, distance, road/house-number, name,
polygon overlap; merged/already-matched penalties, duplicate claims
held). Match at score ≥ 34 with margin, or nearest footprint ≤ 25 m with
matching road (assumptive, flagged). Nearest candidate is sometimes the
wrong building: rejection + reassignment by size/address/name convergence
is an explicit step, with evidence recorded. Unmatched records stay in
the index, tiered A/B/C (structures tier S, never forced into a
footprint). No review gate — proceed straight to sculpting.

**Phase 2 — model queue, in index order.** For each `queued` entry: fetch
nomination Text + Photos PDFs cache-first, sequentially with pauses, stop
on 429 (cache paths recorded in the index, shared by sculptor and judge);
read Section 7 and view the photos; sculpt a **bespoke** script
`models/<state>/<county_slug>/<ref>/sculpt.py` (migrated from
`pipeline/manual/<ref>.py` by `pipeline/migrate_layout.py`; shared helpers
stay in `pipeline/manual/`, paths are repo-root-relative) rooted in the Overture footprint
(plan/orientation/scale), form and features from nomination + photos,
matched building only for complexes. **No generic generator** — generator
output is a labeled placeholder, never a manual model. Render from the
photo viewpoint, compare, iterate. A separate, very critical judge (never
the sculptor; same-agent second passes are labeled as such) scores
massing/roof, openings/bays, features, materials/color, and footprint
fit; below bar means a specific fix, re-render, re-judge. Footprint-fit
< 2.5/5 demotes to held. Most of the time budget goes to sculpting and
the judge loop.

**Anchors.** Sculpt origin is the footprint ring vertex-mean; the index
`web` lon/lat must be that origin, **never** the NRHP locator point
(Civic Center was 57.7 m off that way). `pipeline/model_anchors.py`
backfills/audits `models/model-anchors.json` (bounds-validated);
parquet consumers override with verified anchors. Unverified anchors
(complex/merged/reassigned) keep the index position and stay flagged.

## Publishing: GeoParquet on S3

Protocol: `pipeline/PUBLISHING.md`. The published artifact is
`nrhp_buildings.parquet`, a valid GeoParquet 1.1.0 file (EPSG:4326) with
one row per **finished, publishable, hand-built** model only — held,
queued, and unmatched rows are excluded from publication
(`--include-unpublished` is local inspection only, never published).

- Geometry is the 3D envelope: Polygon Z / MultiPolygon Z footprint
  outline with z = total height, plus `height_m`/`min_z`/`max_z` and a
  bbox covering column. The mesh itself is embedded as `model_blob`
  (GLB converted from the source glTF; `model_sha256` is the source glTF
  hash), alongside GERS/NRHP/name/address, anchor lon/lat, match
  evidence, materials, and provenance JSON.
- Rows are sorted in proper Hilbert-curve order over the dataset extent
  (not partitioned by state) so row groups are spatially compact:
  **32-row groups, ZSTD level 19, GLB blobs**. Readers prune row groups
  by bbox statistics in the footer and range-fetch only intersecting
  groups, nearest the viewport centre first, stopping at the 40-model
  resident cap.
- Published to S3 bucket **`yetigeolabs-nrhp-usw2`** (us-west-2, bucket
  root): versioned `v<date>-<sha8>.parquet`, `latest.parquet`, and
  `latest.json`. Public endpoint:
  `https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/latest.parquet`
  (range requests + CORS verified). The older `yetigeolabs-usw2/nrhp/`
  prefix is a different, private project — do not publish there.
  CloudFront (`nrhp.yetigeolabs.com`) is planned, not yet the public path.

## Map site

`site/` is a Vite + TypeScript app. Components: `MapView` (Americana
basemap, Overture extrusions excluding NRHP buildings, terrain, dots),
`ModelLayer` (Three.js custom layer, zoom ≥ 13.5, cap 40 resident),
`SearchBox`, `DetailPanel` (provenance), `StatusBar`.

Models come from the S3 parquet, not from git: a MapLibre custom
protocol (`site/src/geoparquet/protocol.ts`, `geoparquet://viewport…`,
`geoparquet://tile/{z}/{x}/{y}…`) over a client
(`site/src/geoparquet/client.ts`) that reads the parquet footer **once**
at initialization, caches row-group bbox statistics, then intelligently
range-requests only the intersecting row groups/columns per viewport,
with in-flight dedup and row-group/model caching. Blobs are parsed
directly with `GLTFLoader.parse` (binary blobs must stay binary —
hyparquet `utf8: false`). Catalog/dots/search/extrusion exclusion come
from the same client's `queryCatalog()` (catalog columns only, no
blobs). Set `VITE_PARQUET_URL` at build time to point at another endpoint.

## Workflows: Pages vs S3

Active workflows live in `.github/workflows/` (owner-landed; the Muse
GitHub App has no Workflows permission, so prepared copies in
`pipeline/workflows/` are templates, not active):

- **Parquet → S3** runs **on demand** (manual dispatch on `main`;
  owner is removing the per-push trigger): builds the manual-only
  parquet and publishes it to `yetigeolabs-nrhp-usw2` via GitHub OIDC
  (`arn:aws:iam::812718984223:role/NRHPGithubPublish`, hardcoded — the
  role ARN is not a secret; the OIDC trust on this repo's `main` branch
  is the protection; do not add an `environment:`, it changes the OIDC
  subject claim).
- **Site → GitHub Pages** builds `site/dist` with Vite and deploys it via
  GitHub Actions (Pages source must be set to GitHub Actions). Pages
  serves the page; S3 serves the data. An older Pages workflow that
  copied `models/montana/by-gers/` is obsolete since the county refactor
  and must not be revived — it served a stale 650-model catalog.
- A site/models sync to the S3 bucket root also exists from the publish
  PR; the parquet keys at bucket root must not be deleted by any
  `--delete` sync.

After any push/deploy, verify served state directly (page assets,
`latest.json`, a range request returning 206 with a `PAR1` footer, one
model, a bogus URL 404). Landed in git ≠ deployed ≠ rendered.

## Run it

```bash
# Map (dev / build / typecheck / protocol test)
cd site && npm install
npm run dev
npm run typecheck && npm run build
npm run test:protocol

# County indexes: validate (no manifest generation exists)
python3 pipeline/county_index.py validate

# Anchors audit/backfill
python3 pipeline/model_anchors.py

# GeoParquet build (needs pyarrow, shapely, pyyaml) + local S3 publish dry-run
python3 pipeline/build_geoparquet.py
python3 pipeline/publish_s3.py            # dry-run; --execute uploads with AWS creds
```

Pipeline work itself is agent-run per `pipeline/SKILL-DRAFT.md` and
`pipeline/MODEL_PIPELINE.md`: pick a county, run Phase 1 into its
`index.yaml`, then churn the Phase 2 queue in index order, pushing small
batches (models first, county index last). Parquet rebuild + S3
publish is **on demand** (manual dispatch), not per push — churn pushes
must not assume or trigger a rebuild. No OSM edits without explicit
owner say-so; validated OSM change records are prepared, not applied.

## Invariants

- NRHP canonical for what the building is; Overture roots/size.
- Manual means bespoke, from nomination text actually read and photos
  actually seen, with a critical-judge loop. No procedural cheating.
- Published parquet = hand-built finished models only.
- Uncertainty (assumptive matches, held reasons, unverified anchors,
  text-only/substitute evidence) is labeled in the index, never smoothed.
- Never the OSM Overpass API. Pace NPS fetches; stop on 429.
