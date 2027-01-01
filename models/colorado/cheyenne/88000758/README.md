---
nrhp_ref: 88000758
name: Cheyenne County Jail
state: colorado
county: cheyenne
city: Cheyenne Wells
address: 85 W. Second St.
gers_id: 0c273114-2bdf-41c8-bc91-840a2805faaf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.35118875555555
lat: 38.82060953333333
eave_height_m: 6.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000758
sculpt: sculpt.py
anchor:
  lon: -102.35118875555555
  lat: 38.82060953333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c3d265d6779659c01288d7f50b694340f797384d7a9659c02ffda60b0c694340df556a517a9659c0124658f90a6943405c2cfb647b9659c0778192020b694340f607ca6d7b9659c08ab03ca308694340860a69e87a9659c00d33349e0869434020e637f17a9659c0b521b53f0669434016e8c9eb779659c01b2fdd2406694340c3d265d6779659c01288d7f50b694340
  bbox:
  - -102.3512835
  - 38.8205
  - -102.3510643
  - 38.8206801
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000758 — Cheyenne County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; irregular plan simplified to footprint rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1894 Romanesque jail, flat roof irregular 1/1.5/2-story, brick stuccoed 1905 coursed as stone blocks, 3-bay front, recessed round-arch entrance, 2-story octagonal tower bay, tall narrow segmental-arch barred windows stone sills, corbelled cornice. Photo1 viewed.

## Match decision

Chosen GERS `0c273114-2bdf-41c8-bc91-840a2805faaf` v2, candidate #0, score 90.0, dist 0.0 m,
area 327.3 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none; irregular plan simplified to footprint rectangle.
Anchor = footprint ring vertex-mean (-102.35118875555555, 38.82060953333333), never the NRHP point [-102.35127311599996, 38.82059953800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×18.8 m block on footprint axes (u at 88.9°,
   front at +v), flat roof, eave 6.4 m / total 7.2 m.
2. Openings/features: 3 front bays, 2 floor(s), arch windows, central door;
   features: tower,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.72, 0.62, 1] roof [0.4, 0.38, 0.35, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 88000758 Cheyenne County Jail

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 3 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: irregular 1/1.5/2-story massing and 2-story octagonal tower bay lost in a uniform flat-roof square block; recessed round-arch entrance not legible
footprintProblem: none
