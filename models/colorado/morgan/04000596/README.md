---
nrhp_ref: 04000596
name: Fort Morgan State Armory
state: colorado
county: morgan
city: Fort Morgan
address: 528 State St.
gers_id: 8b98d15b-3e51-4b2e-9659-f67354e97788
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.79979585999999
lat: 40.2536274
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000596
sculpt: sculpt.py
anchor:
  lon: -103.79979585999999
  lat: 40.2536274
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0aaa1c332f359c0bccadaa6782044404b02d4d432f359c0d0a3987274204440fcabc77d2bf359c02446cf2d742044405bb4006d2bf359c0106d116278204440e0aaa1c332f359c0bccadaa678204440
  bbox:
  - -103.7999775
  - 40.2535455
  - -103.7995255
  - 40.253682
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

# 04000596 — Fort Morgan State Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 8.4m. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Rectangular approx 51x125ft 2-story tan/red brick armory, bowstring-truss roof behind front, recessed central bay raked parapet corbelled arches, 3 round-arch 9/9 2nd windows, battered towers, brick chimney. Photo1 viewed.

## Match decision

Chosen GERS `8b98d15b-3e51-4b2e-9659-f67354e97788` v2, candidate #0, score 31.6, dist 8.4 m,
area 543.0 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 8.4m'].
Footprint problem: assumptive nearest 8.4m.
Anchor = footprint ring vertex-mean (-103.79979585999999, 40.2536274), never the NRHP point [-103.79966950799997, 40.25347209800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.1×14.2 m block on footprint axes (u at 178.6°,
   front at +v), gable roof, eave 8.6 m / total 10.2 m.
2. Openings/features: 5 front bays, 2 floor(s), arch windows, central door;
   features: towers2,chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.72, 0.55, 0.4, 1] roof [0.4, 0.38, 0.36, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 04000596 Fort Morgan State Armory

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: battered towers, raked parapet with corbelled arches and bowstring roof behind front barely legible; long armory massing matches
footprintProblem: none
