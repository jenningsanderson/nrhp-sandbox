---
nrhp_ref: 99000483
name: Pipe Line School
state: colorado
county: mesa
city: Glade Park
address: 101 16.5 S Rd.
gers_id: 454a0469-18a8-4c74-948d-b7698c6bab67
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7412843875
lat: 38.9971212
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000483
sculpt: sculpt.py
anchor:
  lon: -108.7412843875
  lat: 38.9971212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000731D99FD702F5BC06419879FA47F4340132631AD722F5BC0292FE873A47F4340AEA5DB6D722F5BC0A31B06989E7F4340D8FCAEBE702F5BC0DE05A5C39E7F434020F12BD6702F5BC0D1ADD7F4A07F4340145D177E702F5BC0A2293BFDA07F4340EAF4728E702F5BC012691B7FA27F4340F68887E6702F5BC042EDB776A27F4340731D99FD702F5BC06419879FA47F4340
  bbox:
  - -108.7413743
  - 38.9970274
  - -108.741241
  - 38.9972114
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000483 — Pipe Line School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Pipe Line School one-story wood drop siding white tan trim classroom 63x24ft central hipped vestibule east, hipped brown asphalt wide eaves rafter tails, five windows each side entry, high west windows.

## Match decision

assumptive nearest score21 dist19m 187m2 vs documented 153m2+vestibule; flagged.
Chosen GERS `454a0469-18a8-4c74-948d-b7698c6bab67` v1, score 20.9, dist 19.1 m,
area 187 m², margin 3.4, sources OpenStreetMap, Overture height None, name None, evidence ['dist 19.1m'].
Anchor = footprint ring vertex-mean (-108.7412843875, 38.9971212), never the NRHP point [-108.74158918199998, 38.99713176500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.8×10.7 m block (u at -86.2°, front +v), hip roof, 1 story.
2. Openings/features: 6 front/back bays, 1 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 6.2 m — one-story school form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 99000483 Pipe Line School (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/3.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: hipped school massing matches but central hipped vestibule absent and five-window side rhythm sparse/irregular
footprintProblem: none — assumptive match
