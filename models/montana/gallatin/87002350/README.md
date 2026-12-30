---
nrhp_ref: '87002350'
nrhp_refs_all:
- '87002350'
name: Peterson House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 216 N. Wallace
gers_id: db020989-defa-4fac-93ff-f4e068d22bf0
status: finished
publishable: true
held_reason: null
lon: -111.02818568571429
lat: 45.68206897142857
eave_height_m: 6.0
total_height_m: 7.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002350
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Polygon 19.7x11.5m is house + rear additions (NE addition lobe), not facade width;
    model fills polygon as main L-plan + additions with porch recessed into NW front. Manifest total 10.1m
    rejected vs lidar 6.0m/photo proportion (ridge 6.4m).
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002350.py
model_file: models/montana/gallatin/models-by-gers/db020989-defa-4fac-93ff-f4e068d22bf0.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.02818568571429
  lat: 45.68206897142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000070000003883bf5fccc15bc049d16f044ed74640c7269e58ccc15bc06c45f69c4fd74640b93bc670d0c15bc06c7308c14fd7464030b4df7fd0c15bc08b9823754cd74640af0f4647cdc15bc0c7269e584cd74640a9f34d3fcdc15bc0858dfc0b4ed746403883bf5fccc15bc049d16f044ed74640
  bbox:
  - -111.0283508
  - 45.6820174
  - -111.0280973
  - 45.6821214
  index_anchor_offset_m: 3.96
---

# 87002350 — Peterson House

216 N. Wallace, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `db020989-defa-4fac-93ff-f4e068d22bf0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002350.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-and-one-half story, single family residence has an L-shaped plan with an open front porch in the interior joint of the ell
- porch has a shed roof, a solid railing and is supported by squared wood posts with decorative knee braces
- two offset front entrances with one-over-one double hung windows
- common bond brick with diamond cut shingles in the gable ends
- gable roof is covered with dark green asphalt shingles and has two chimneys, one brick and one metal
- brick addition to the rear... completed by 1904

## Footprint mismatch

Polygon 19.7x11.5m is house + rear additions (NE addition lobe), not facade width; model fills polygon as main L-plan + additions with porch recessed into NW front. Manifest total 10.1m rejected vs lidar 6.0m/photo proportion (ridge 6.4m).

## Gaps

- Text says rear addition '(west)' contradicting photo caption 'looking east' (facade west); additions placed east/rear per footprint
- Rear addition fenestration/roof split inferred
- Only west facade photographed; side/rear windows regularized

## Judge / review summary

_No judge/review summary recorded in index.yaml._
