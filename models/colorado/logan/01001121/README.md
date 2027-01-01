---
nrhp_ref: 262737
name: Sterling Public Library
state: colorado
county: logan
city: Sterling
address: 210 S. 4th St.
gers_id: 75124251-4858-47ca-8871-6d5411784b6d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.21126784444444
lat: 40.62319338888889
eave_height_m: 4.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001121
sculpt: sculpt.py
anchor:
  lon: -103.21126784444444
  lat: 40.62319338888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e652019c83cd59c03d79fdeec24f4440bcd0b76084cd59c0abeeec86c84f444092ec116a86cd59c02381abe1c74f44400f25ff3886cd59c0b874cc79c64f4440744694f686cd59c0dc92663dc64f4440f1225d7d86cd59c0a88b14cac24f44406859f78f85cd59c06726bd14c34f44402d86617685cd59c02b84d558c24f4440e652019c83cd59c03d79fdeec24f4440
  bbox:
  - -103.2113625
  - 40.6231185
  - -103.2111578
  - 40.6233071
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001121 — Sterling Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 13.2m; footprint larger/L-shaped vs text rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Classical 1-story+raised basement library approx 61x31ft, two-tone brick dark basement tan main, hipped asphalt roof central cross-gable pedimented entry, boxed eaves modillion cornice, 3 entrances. Photo1 viewed (trees).

## Match decision

Chosen GERS `75124251-4858-47ca-8871-6d5411784b6d` v4, candidate #0, score 26.8, dist 13.2 m,
area 252.3 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 13.2m'].
Footprint problem: assumptive nearest 13.2m; footprint larger/L-shaped vs text rectangle.
Anchor = footprint ring vertex-mean (-103.21126784444444, 40.62319338888889), never the NRHP point [-103.21100465799998, 40.623113387000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.6×9.4 m block on footprint axes (u at 101.6°,
   front at +v), hip roof, eave 4.8 m / total 7.0 m.
2. Openings/features: 5 front bays, 1 floor(s), rect windows, central door;
   features: steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.75, 0.6, 0.42, 1] roof [0.35, 0.32, 0.3, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 01001121 Sterling Public Library

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2.5 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: central cross-gable pedimented entry and modillion cornice absent, two-tone brick weak; footprint larger/L-shaped vs text rectangle
footprintProblem: too-big
