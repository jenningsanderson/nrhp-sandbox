---
nrhp_ref: 01001194
name: Central Platoon School
state: colorado
county: morgan
city: Brush
address: 411 Clayton St.
gers_id: dd26808e-5c3d-406b-81cb-e5adf29e6d4c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.62269812307692
lat: 40.25790855384616
eave_height_m: 8.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001194
sculpt: sculpt.py
anchor:
  lon: -103.62269812307692
  lat: 40.25790855384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000205b3bf6d8e759c0ed35f39a0d2144404d0faf90dee759c011829f820d21444011532289dee759c0b443577d092144407735d483dde759c031c15f8209214440dc42fc68dde759c0f1a6b62ffb2044408ea2186adee759c008e9842bfb204440be26b561dee759c046e5cbb0f6204440b2bd71add1e759c03a0900e9f62044404d9940b6d1e759c05c430477fb20444026d35746d9e759c01a547655fb204440f665c460d9e759c07226b737092144401a3f43eed8e759c09ca5643909214440205b3bf6d8e759c0ed35f39a0d214440
  bbox:
  - -103.6229593
  - 40.2575284
  - -103.6221727
  - 40.2582277
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001194 — Central Platoon School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged school+additions footprint 2451m2; modelled original massing. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Tan brick school L/I-plan, 2-story classroom center truncated hip clay-tile roof, flat parapet gym/auditorium wings, terra-cotta belt/frieze/cornice, tall brick chimney, 5-bay main facade arched terra-cotta entry, multi-light sash. Photo1 viewed. Footprint includes additions.

## Match decision

Chosen GERS `dd26808e-5c3d-406b-81cb-e5adf29e6d4c` v2, candidate #0, score 90.0, dist 0.0 m,
area 2451.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: merged school+additions footprint 2451m2; modelled original massing.
Anchor = footprint ring vertex-mean (-103.62269812307692, 40.25790855384616), never the NRHP point [-103.62270112099998, 40.257949963000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted 52×24 m block on footprint axes (u at 115.4°,
   front at +v), hip roof, eave 8.4 m / total 10.4 m.
2. Openings/features: 7 front bays, 2 floor(s), rect windows, central door;
   features: chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.76, 0.62, 0.44, 1] roof [0.55, 0.35, 0.25, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 01001194 Central Platoon School

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2.5 (mean 2.90)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat parapet gym/auditorium wings and arched terra-cotta entry lost under oversized hip roof; footprint merged with additions
footprintProblem: too-big
