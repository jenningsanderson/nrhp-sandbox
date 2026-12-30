---
nrhp_ref: '94000917'
nrhp_refs_all:
- '94000917'
name: Thibodeau Electric Shop
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 313 2nd Ave. W.
gers_id: 206412b5-865f-41b4-b168-5c0bc3436b36
status: finished
publishable: true
held_reason: null
lon: -114.31518700000001
lat: 48.194578039999996
eave_height_m: 4.12
total_height_m: 5.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000917
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000917.py
model_file: models/montana/flathead/models-by-gers/206412b5-865f-41b4-b168-5c0bc3436b36.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31518700000001
  lat: 48.194578039999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000324ff8b62a945cc005210f33ea1848405904b5ce2e945cc05953b4cde8184840368d92fc2d945cc0cd34ab88e4184840d93741e529945cc0790206eee5184840324ff8b62a945cc005210f33ea184840
  bbox:
  - -114.3153569
  - 48.1944743
  - -114.3150571
  - 48.1946472
  index_anchor_offset_m: 2.42
---

# 94000917 — Thibodeau Electric Shop

313 2nd Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `206412b5-865f-41b4-b168-5c0bc3436b36`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000917.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Constructed of red brick, the one-story building has a recessed central entry (not original) and decorative corbeling across the cornice
- A large rear bay has been filled in with T-111, as have some of the front display windows
- foundation: CONCRETE / roof: ASPHALT / walls: BRICK

## Gaps

- South side elevation not photographed; sparse windows inferred plain
- Parapet heights by photo proportion vs entry door; Overture ML 4.12m taken as flat roof behind parapet
- Painted wall sign and blade-sign lettering omitted (blank board only)
- Neighbouring low building in photo p.1 is not the subject and is not modelled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
