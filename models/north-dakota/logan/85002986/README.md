---
nrhp_ref: '85002986'
name: Logan County Courthouse
state: north-dakota
county: Logan
city: Napoleon
address: 301 Broadway
gers_id: 926d1fa9-3324-42a1-a5c1-2df80fb0ec12
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shallow 1978 hip
  fixed and bays denser; brick still rendered beige vs photo brick, portico detail thin.
lon: -99.7687881
lat: 46.503324649999996
eave_height_m: 9.2
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002986.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002986.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002986
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shallow 1978 hip
    fixed and bays denser; brick still rendered beige vs photo brick, portico detail thin.
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 2.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.7687881
  lat: 46.503324649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5958cad31f158c0f086342a7040474032b495f235f158c09783ea307040474044f174f835f158c0597e2ab869404740b7d26bb331f158c0b28174b169404740a5958cad31f158c0f086342a70404740
  bbox:
  - -99.7689191
  - 46.5032255
  - -99.7686571
  - 46.5034238
publishable: false
---

# 85002986 — Logan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Nomination description + Photos (from southwest, 1984) read/viewed. Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

building certain: point-in-footprint + exact name match, score 115. Chosen GERS `926d1fa9-3324-42a1-a5c1-2df80fb0ec12` v3,
438.9 m², score 115.0, 0.0 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-99.7687881, 46.503324649999996), never the NRHP point.
No identity/footprint flag; status finished pending judge.

## Model / stages

1 composite rectangle + centre infill bay, hipped roof; 2 two porticoed west entrances, centre triple windows, south jail entrance; 3 limestone bands/cornice, quoins, basement windows, chimney. Rendered vs 1984 photo.

## Stage-5 fix round (2026-12-30)

1978 hipped roof lowered to a shallow hip (ridge 11.7 m to 10.55 m, longer ridge line); side/rear window rhythm densified to the photo grid and brick darkened. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
