---
nrhp_ref: '94000890'
nrhp_refs_all:
- '94000890'
name: Gregg--Moses House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 27 8th Ave. W.
gers_id: ce6181b9-3ffe-4973-ac9d-fe4638e71003
status: finished
publishable: true
held_reason: null
lon: -114.3234313
lat: 48.1965387
eave_height_m: 5.0
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000890.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000890.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000890
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Stepped plus-shaped OSM polygon (12.4x7.3m in its axes, porch traced 3.4m wide,
    rear block 5.3m deep) does not match square four-square block in photos; model uses footprint extent/axes
    with main corners filled, full-width porch, rear addition width 4.34m as traced.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000890.py
model_file: models/montana/flathead/models-by-gers/ce6181b9-3ffe-4973-ac9d-fe4638e71003.gltf
index: models/montana/flathead/index.yaml
---

# 94000890 — Gregg--Moses House

27 8th Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `ce6181b9-3ffe-4973-ac9d-fe4638e71003`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000890.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- four-square residence with wide eaves and a truncated hipped roof covered with wood shingles
- The siding is painted wood shingles
- hipped-roof front porch has a shingled railing and square porch supports
- two corbeled brick chimneys in the center of the house
- narrow belt of wood below the second-floor windows
- shed-roofed addition at the rear with a modern door

## Footprint mismatch

Stepped plus-shaped OSM polygon (12.4x7.3m in its axes, porch traced 3.4m wide, rear block 5.3m deep) does not match square four-square block in photos; model uses footprint extent/axes with main corners filled, full-width porch, rear addition width 4.34m as traced.

## Gaps

- Footprint stepped plus-shape vs square four-square in photos; extent/axes used, corners filled, porch widened to full width per p.1
- Manifest area-default heights 5.0/8.02 rejected; eave/top/chimney by photo proportion
- North elevation partly treed in p.3; window placement partly inferred
- Noncontributing rear garage (p.11) omitted
- Paint colour inferred from B&W photos (light painted shingle)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
