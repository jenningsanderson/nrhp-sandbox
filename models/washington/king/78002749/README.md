---
nrhp_ref: '78002749'
nrhp_refs_all:
- '78002749'
name: Arctic Building
state: washington
county: King
county_slug: king
city: Seattle
address: 306 Cherry St.
gers_id: bfc0ed92-1b86-4d9a-86c3-4d056af82a04
status: finished
publishable: true
held_reason: null
lon: -122.33198808571429
lat: 47.603777228571424
eave_height_m: 31.4
total_height_m: 34.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002749
  review: pipeline/manual-review/78002749-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review
    not claimed) judgeSelfCheck: features=3.0, footprint=4.5, massing=4.0, materials=3.5, openings=3.5
    reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/78002749.py
model_file: models/washington/king/models-by-gers/bfc0ed92-1b86-4d9a-86c3-4d056af82a04.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.33198808571429
  lat: 47.603777228571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000e00000098158a743f955ec0f525c05543cd47406e7fd3603f955ec0d8de026443cd4740efcfa0fc38955ec099f628b748cd4740d69ea39f3a955ec0e56d5b4a4ccd4740996379573d955ec035f8b13852cd4740bc783f6e3f955ec07e96427b50cd47403807191241955ec00d85741d4fcd47408453d5ba43955ec008a062e64ccd47407e9301fb43955ec0d3bab2b04ccd474009cecfc33f955ec049522d7d43cd47405cb521b53f955ec0015eb06543cd4740331f6ba13f955ec0f525c05543cd47404b4a308b3f955ec078a8b75043cd474098158a743f955ec0f525c05543cd4740
  bbox:
  - -122.3322742
  - 47.6036168
  - -122.3316032
  - 47.6040717
  index_anchor_offset_m: 1.36
---

# 78002749 — Arctic Building

306 Cherry St., Seattle, King County, Washington.

Status **finished**. GERS `bfc0ed92-1b86-4d9a-86c3-4d056af82a04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002749.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Orange-brown accent not separate material (blue band only)
- Walrus/polar-bear ornament as medallions
- NE/NW bay rhythm undocumented inference
- Overture h82.4 rejected implausible for 9st; eave 31.4 by story count

## Judge / review summary

Review verdicts: Verdict: FINISHED (sculptor critical self-judge; independent review not claimed) judgeSelfCheck: features=3.0, footprint=4.5, massing=4.0, materials=3.5, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
