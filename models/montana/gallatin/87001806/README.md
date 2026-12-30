---
nrhp_ref: '87001806'
nrhp_refs_all:
- '87001806'
name: House at 22 West Lamme
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 22 W. Lamme
gers_id: ae55add7-bc6d-426d-86bd-7498cc1c0b75
status: finished
publishable: true
held_reason: null
lon: -111.03836745999999
lat: 45.68114224
eave_height_m: 6.5
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001806
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint (OSM via Overture) is a near-rectangle 9.0x16.0m; the L-shaped plan''s
    re-entrant ell is filled by the porch in the footprint. Model decomposes inside the footprint as main
    block + projecting west front wing + porch in NE ell + frame rear addition; wing/porch split and rear-addition
    depth are interpretation. Height: Overture lidar 6.5m taken as eave-ish; eave 6.2m, mansard top 8.8m
    by ph…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001806.py
model_file: models/montana/gallatin/models-by-gers/ae55add7-bc6d-426d-86bd-7498cc1c0b75.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03836745999999
  lat: 45.68114224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000dd0c37e073c25bc028017b9631d74640b2fa7ec575c25bc09946938b31d746409aa1a7b775c25bc0016663ca2cd74640c5b35fd273c25bc090204bd52cd74640dd0c37e073c25bc028017b9631d74640
  bbox:
  - -111.0384382
  - 45.6810544
  - -111.0383192
  - 45.6812008
  index_anchor_offset_m: 1.84
---

# 87001806 — House at 22 West Lamme

22 W. Lamme, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `ae55add7-bc6d-426d-86bd-7498cc1c0b75`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, single-family, brick, Second Empire residence
- L-shaped plan with a mansard-style front porch supported by chamfered posts
- porch located in the ell formed by an extension to one side of the front
- offset front entrance with a transom light above
- one-over-one double hung windows with segmental arch lintels
- upper floor windows cut through the eave line and have gabled dormer roofs built out from the main mansard roof

## Footprint mismatch

Footprint (OSM via Overture) is a near-rectangle 9.0x16.0m; the L-shaped plan's re-entrant ell is filled by the porch in the footprint. Model decomposes inside the footprint as main block + projecting west front wing + porch in NE ell + frame rear addition; wing/porch split and rear-addition depth are interpretation. Height: Overture lidar 6.5m taken as eave-ish; eave 6.2m, mansard top 8.8m by photo proportion.

## Gaps

- Only one nomination photo (front, looking S); side/rear fenestration and side/rear dormers inferred from text and mirrored
- Intersecting main/wing mansards leave a visible valley/step on the east view; real roof junction not photographed
- Segmental-arch lintels approximated with flat trim lintel bands on front paired windows
- Wooden storm windows not modeled
- Second chimney position inferred (one visible in photo, two stated in text)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
