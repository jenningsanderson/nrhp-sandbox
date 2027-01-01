---
nrhp_ref: 92001839
name: Coates Creek Schoolhouse
state: colorado
county: mesa
city: Glade Park
address: D S Rd. 16 mi. W of Glade Park
gers_id: 11110056-cbde-45ef-b760-0e6e3f591c95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.976411025
lat: 38.9485775375
eave_height_m: 2.6
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001839
sculpt: sculpt.py
anchor:
  lon: -108.976411025
  lat: 38.9485775375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000FBA7C06E7D3E5BC01805662A697943404FAC53E57B3E5BC08E63DAED697943406DC262797C3E5BC09F3825C56C79434072C119FC7D3E5BC07BD80B056C794340544C4AE67D3E5BC0A5CD829A6B794340CB65A3737E3E5BC0CFF00B546B794340721D3E447E3E5BC02FE5D76A6A794340A2009BBD7D3E5BC01D041DAD6A794340FBA7C06E7D3E5BC01805662A69794340
  bbox:
  - -108.976468
  - 38.9485219
  - -108.976312
  - 38.9486319
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001839 — Coates Creek Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: one-story peeled whole log school 29ft9x25ft6 8ft high rock/concrete foundation trough corners chinked, cloakroom log siding, pitched board/asphalt roof, two doors.

## Match decision

score112 point-in+name only candidate; 96m2 vs documented 70m2 incl cloakroom.
Chosen GERS `11110056-cbde-45ef-b760-0e6e3f591c95` v2, score 112.1, dist 0.0 m,
area 96 m², margin 112.1, sources OpenStreetMap, Overture height None, name 'Coates Creek School', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.88 'Coates Creek School'"].
Anchor = footprint ring vertex-mean (-108.976411025, 38.9485775375), never the NRHP point [-108.976326256, 38.94855344800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.1×11.4 m block (u at -72.3°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 2.6 m / total 4.8 m — documented 8ft walls eave 2.6 ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 92001839 Coates Creek Schoolhouse (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/4 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: peeled-log school massing matches; windows oversized, cloakroom and two-door arrangement weak, chinking palette-only
footprintProblem: none
