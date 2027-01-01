---
nrhp_ref: 1311345
name: German Evangelical Immanuel Congregational Church
state: colorado
county: morgan
city: Brush
address: 209 Everett St.
gers_id: 89b30937-43ed-44a5-bab8-0c6c5db48157
overture_version: 4
status: finished
held_reason: null
lon: -103.62067822727272
lat: 40.259662999999996
eave_height_m: 7.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001161
sculpt: sculpt.py
anchor:
  lon: -103.62067822727272
  lat: 40.259662999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a899a4e8b7e759c0345651723d214440f54a5986b8e759c0b7d8486d3d2144409c470f8db8e759c0daa8f34d3f2144407d563e70bae759c0ce70033e3f214440d6598869bae759c0aba0585d3d214440b2c52412bbe759c02e2350583d2144409a6c4d04bbe759c072dcce633921444007b64ab0b8e759c0d1121a7739214440e35295b6b8e759c0be2b27463b2144406cdd17e1b7e759c0f9e7b34d3b214440a899a4e8b7e759c0345651723d214440
  bbox:
  - -103.6207929
  - 40.2595639
  - -103.6205981
  - 40.2597444
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001161 — German Evangelical Immanuel Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos (photo1 interior))

1927 Late Gothic Revival red brick church 55x55ft incl 14ft SE bell tower crenellated parapet + lower SW gabled tower, steep cross-gable black asphalt roof, segmental-arch paired entry, basement sash, north chimney. Photo1 interior viewed.

## Match decision

Chosen GERS `89b30937-43ed-44a5-bab8-0c6c5db48157` v4, candidate #0, score 90.0, dist 0.0 m,
area 255.8 m², name None, sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.62067822727272, 40.259662999999996), never the NRHP point [-103.62069059099997, 40.25967378200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×16.8 m block on footprint axes (u at 95.1°,
   front at +v), gable roof, eave 7.6 m / total 11.5 m.
2. Openings/features: 3 front bays, 1 floor(s), gothic windows, central door;
   features: tower,chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.27, 0.2, 1] roof [0.18, 0.18, 0.2, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 05001161 German Evangelical Immanuel Congregational Church

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos (photo1 interior); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 3.5, footprint fit 4.5 (mean 3.50)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: SE bell tower crenellated parapet and lower SW gabled tower simplified to one token tower; steep cross-gable massing matches text (exterior photo not digitized in set viewed)
footprintProblem: none
