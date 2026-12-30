---
nrhp_ref: '86000297'
nrhp_refs_all:
- '86000297'
name: Coos Bay Carnegie Library
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 515 Market St.
gers_id: 382dbca6-62cb-4c89-847a-f620be48fd6e
status: finished
publishable: true
held_reason: null
lon: -124.21732189999999
lat: 43.3692301
eave_height_m: 6.3
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000297
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000297.py
model_file: models/oregon/coos/models-by-gers/382dbca6-62cb-4c89-847a-f620be48fd6e.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21732189999999
  lat: 43.3692301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000357a3540e90d5fc03743609b43af4540b2c3f3adea0d5fc03743609b43af4540b2c3f3adea0d5fc0d9603cde3faf4540664f5d54e60d5fc0d9603cde3faf4540664f5d54e60d5fc03743609b43af45408390e2d2e70d5fc03743609b43af45408390e2d2e70d5fc0a269e44e44af4540357a3540e90d5fc0a269e44e44af4540357a3540e90d5fc03743609b43af4540
  bbox:
  - -124.2174487
  - 43.3691366
  - -124.2171832
  - 43.3692721
  index_anchor_offset_m: 4.06
---

# 86000297 — Coos Bay Carnegie Library

515 Market St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `382dbca6-62cb-4c89-847a-f620be48fd6e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000297.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.

## Gaps

- Dentils/portal grille simplified; chimney in photo modelled small

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000297 Coos Bay Carnegie Library — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: 382dbca6-62cb-4c89-847a-f620be48fd6e · Coos Bay, Coos County · 515 Market St.
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/86000297-Text.pdf` / `86000297-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000297.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000297.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/86000297
Script: `pipeline/manual/86000297.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/382dbca6-62cb-4c89-847a-f620be48fd6e/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: 1 story + raised basement, rectangular, central pedimented Doric portico, stucco, water table, dentil cornice, low hip shingle roof, tripartite round-arch windows, colossal arched portal
- Photos viewed: north front portico+pediment, arched portal, tripartite arches flanking, raised basement, low hip roof

Footprint fit: Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.
Match: confidence high, distance 0.0m, area 289m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint'].

Iterations (2):
Render1 portico/tripartite read vs north photo. Render2 added photo chimney.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Dentils/portal grille simplified; chimney in photo modelled small

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: brown rectangular portal vs colossal dark arched portal in north photo 1B; chimney (9.15m) topped pediment. Fix: dark glass arched portal panel, Doric column boxes flanking, wider entablature, chimney lowered to 8.28m. Render3 viewed. Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
