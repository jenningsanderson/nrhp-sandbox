---
nrhp_ref: '94000894'
nrhp_refs_all:
- '94000894'
name: Johnson--Lee House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 651 2nd Ave. W. N.
gers_id: 8b75098f-531a-4086-bafc-ba6617279828
status: finished
publishable: true
held_reason: null
lon: -114.31939766
lat: 48.205863640000004
eave_height_m: 4.71
total_height_m: 7.19
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000894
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000894.py
model_file: models/montana/flathead/models-by-gers/8b75098f-531a-4086-bafc-ba6617279828.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31939766
  lat: 48.205863640000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000fbfd07fd71945cc0dec199a95a1a4840ba84436f71945cc05c7924b9571a48400e16a98b6f945cc091e80a5b581a4840508f6d1970945cc01331804b5b1a4840fbfd07fd71945cc0dec199a95a1a4840
  bbox:
  - -114.3194573
  - 48.2058021
  - -114.3193082
  - 48.2059111
  index_anchor_offset_m: 1.35
---

# 94000894 — Johnson--Lee House

651 2nd Ave. W. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `8b75098f-531a-4086-bafc-ba6617279828`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000894.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story wood frame residence with Craftsman-style details including the wide bracket-supported eaves, the full-width hipped front porch supported by groups of four columns on piers sided with wood shingles, and the gabled dormers on the north and south
- wood shingles in the gable ends and the dormers and below the first-floor window sills
- diamond-shaped window in the entry
- At the rear of the lot is a one-car garage

## Gaps

- Rear shed porch projects beyond footprint (photo-evidenced).
- Contributing rear garage not modeled (separate footprint).
- Palette inferred from B/W photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
