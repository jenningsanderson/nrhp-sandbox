---
nrhp_ref: '94000920'
nrhp_refs_all:
- '94000920'
name: Walker House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 1122 First Ave. W.
gers_id: 52419611-f881-4bb7-8310-c06684d48a83
status: finished
publishable: true
held_reason: null
lon: -114.3114887
lat: 48.1871935
eave_height_m: 4.69
total_height_m: 6.87
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000920.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000920.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000920
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint is a clean rotated rectangle 13.4x11.0m and fits the house+porch+rear
    addition envelope well. Orientation is the uncertainty: facade assigned to the SW long edge (porch
    wrapping SE side per p.3); if street frontage proves the opposite long edge, model should be rotated
    180 degrees in plan. No size mismatch.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000920.py
model_file: models/montana/flathead/models-by-gers/52419611-f881-4bb7-8310-c06684d48a83.gltf
index: models/montana/flathead/index.yaml
---

# 94000920 — Walker House

1122 First Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `52419611-f881-4bb7-8310-c06684d48a83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000920.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- hipped and gabled roof with Japanese-inspired wide flared eaves
- two windows with diamond-shaped panes in the wrap-around front porch
- fluted square porch-support columns
- a front bay window
- a small dormer in the northeast corner
- siding is narrow-reveal clapboard

## Footprint mismatch

Footprint is a clean rotated rectangle 13.4x11.0m and fits the house+porch+rear addition envelope well. Orientation is the uncertainty: facade assigned to the SW long edge (porch wrapping SE side per p.3); if street frontage proves the opposite long edge, model should be rotated 180 degrees in plan. No size mismatch.

## Gaps

- Rear garage (photo p.5) not modeled: separate rear building
- Principal facade taken as SW long footprint edge; photo captions 'asf E/SE' are ambiguous and front orientation is inferred from footprint rotation + porch wrap in p.3
- Diamond panes suggested with diamond discs in porch windows, not true leaded geometry
- Upper-story window count inferred: snow/backlit photos pp.1,3 obscure facade detail
- Wall color inferred light clapboard from B&W photos; text gives no color

## Judge / review summary

_No judge/review summary recorded in index.yaml._
