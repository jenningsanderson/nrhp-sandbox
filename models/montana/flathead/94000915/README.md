---
nrhp_ref: '94000915'
nrhp_refs_all:
- '94000915'
name: Smith House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 476 Fourth Ave. E. N.
gers_id: 4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15
status: finished
publishable: true
held_reason: null
lon: -114.31038094285714
lat: 48.205562314285714
eave_height_m: 6.81
total_height_m: 8.73
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000915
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
  footprint_mismatch: 'Minor: footprint used as-is with wrap porch and south bay inside it; main/front-wing
    split at the footprint notch (u=2.7) and porch depth are interpretation of S7+photos.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000915.py
model_file: models/montana/flathead/models-by-gers/4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31038094285714
  lat: 48.205562314285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000047ae9b52de935cc0020b05114e1a484024ca8399db935cc06155bdfc4e1a4840fbbd03f2db935cc0c5e6e3da501a4840c548e5dcdc935cc0728c648f501a48402ab2310add935cc0c4cc3e8f511a4840882760e0de935cc0895869f7501a484047ae9b52de935cc0020b05114e1a4840
  bbox:
  - -114.3104783
  - 48.2055074
  - -114.3102783
  - 48.205614
  index_anchor_offset_m: 0.49
---

# 94000915 — Smith House

476 Fourth Ave. E. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000915.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1½-story Smith House
- gambrel-roofed transitional Colonial Revival residence
- wrap-around front porch, square columns
- gambrel-roofed front wing, gabled rear wing
- leaded glass window in the front
- bay window on the south

## Footprint mismatch

Minor: footprint used as-is with wrap porch and south bay inside it; main/front-wing split at the footprint notch (u=2.7) and porch depth are interpretation of S7+photos.

## Gaps

- Contributing side-gabled two-car garage at rear of lot (Photo p.11) not modeled - matched footprint is the house.
- Porch and south bay taken as inside the Overture footprint; exact wall/porch split is interpretation.
- Leaded-glass pattern not modeled beyond divided window geometry.
- Kitchen rear extension mentioned as in-progress in 1993 nomination; enclosed rear porch modeled per Photos pp.7/9, extension extent uncertain.
- Chimney top ~10.4m exceeds 8.73m roof peak; totalHeightM is roof peak.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
