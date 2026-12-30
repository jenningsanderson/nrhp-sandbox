---
nrhp_ref: '94000916'
nrhp_refs_all:
- '94000916'
name: Snyder House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 514 8th Ave. W.
gers_id: 7a69305e-3db3-46a6-94ad-8c4775a88010
status: finished
publishable: true
held_reason: null
lon: -114.32399718571428
lat: 48.1915757
eave_height_m: 5.06
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000916
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000916.py
model_file: models/montana/flathead/models-by-gers/7a69305e-3db3-46a6-94ad-8c4775a88010.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32399718571428
  lat: 48.1915757
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000221c0ea6bc945cc092aa926d851848408754ac75bd945cc0924e6e25851848403a162532bd945cc02e7590d7831848401e650e93ba945cc0f2fa82cc84184840ca1efc1fbb945cc061aaf46e871848404cf7dfefbc945cc06efc89ca86184840221c0ea6bc945cc092aa926d85184840
  bbox:
  - -114.3240637
  - 48.1915235
  - -114.3238876
  - 48.1916331
  index_anchor_offset_m: 3.12
---

# 94000916 — Snyder House

514 8th Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `7a69305e-3db3-46a6-94ad-8c4775a88010`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000916.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- transitional Colonial Revival-style Snyder House has a rectangular plan with almost-full front and rear porches
- cross-gabled metal-covered roof has returned eaves
- siding is wood clapboard with decorative shingles in the gable ends on all four sides and in the gabled pediment over the porch roof
- windows are wood double-hung one-over-one-light units. Each of the first-floor front windows has a stained glass transom, and there is a bay window on the south
- porch supports are turned and fluted and have scrollwork at the tops, and the hipped porch has a pediment
- brick chimney is in the center of the house

## Gaps

- Footprint is a rotated approx 12.3x9.2 m OSM rectangle with west notch; model built in local frame at those dimensions and rotated 15 degrees to match footprint orientation. Front assumed east-ish (+x local) from address/gable/bay-south evidence; coordinator should verify front direction against parcel/street before map placement.
- No dimensions/heights in text; ML height 5.06 m rejected as ridge height (photos show steep cross gables well above eave); eave 3.65 m, ridge 7.55 m inferred from photo proportions and door scale.
- Wall/roof colors from B/W photos only: mid warm-gray clapboard, dark metal roof; stained-glass transoms shown as accent band, swags/scrollwork simplified.
- North side fenestration partly inferred from photo p.5 + cross-gable symmetry; rear deck, garage and shed not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
