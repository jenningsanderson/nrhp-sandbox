---
nrhp_ref: 10000216
name: Lincoln School
state: colorado
county: morgan
city: Fort Morgan
address: 914 State St.
gers_id: 8b2fd7f8-a669-456a-9821-29fc5fb99dc7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.7996856
lat: 40.2585914
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000216
sculpt: sculpt.py
anchor:
  lon: -103.7996856
  lat: 40.2585914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043e55fcb2bf359c07aa52c431c21444010919a7631f359c00932022a1c2144404015376e31f359c06090f469152144407369fcc22bf359c0d1031f831521444043e55fcb2bf359c07aa52c431c214440
  bbox:
  - -103.799894
  - 40.258466
  - -103.799546
  - 40.258675
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000216 — Lincoln School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1-story rectangular red brick school garden basement, banded rustication central bay, wide-eave hipped wood roof, side bays set back 6ft, central entrance stoop 6 steps, paired 1/1 windows stone sills. Photos not digitized (PNG).

## Match decision

Chosen GERS `8b2fd7f8-a669-456a-9821-29fc5fb99dc7` v2, candidate #0, score 90.0, dist 0.0 m,
area 673.0 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.7996856, 40.2585914), never the NRHP point [-103.79981309599998, 40.258654000000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×22.9 m block on footprint axes (u at 1.0°,
   front at +v), hip roof, eave 4.6 m / total 6.8 m.
2. Openings/features: 5 front bays, 1 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.27, 0.2, 1] roof [0.35, 0.3, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 10000216 Lincoln School

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 4.5 (mean 3.50)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: banded-rustication central bay and set-back side bays not differentiated; wide-eave hip, garden basement and paired windows match text
footprintProblem: none
