---
nrhp_ref: 86000177
name: US Post Office--Fort Morgan Main
state: colorado
county: morgan
city: Fort Morgan
address: 300 State St.
gers_id: fa8eb54a-f17e-44c4-9e34-b76e094bbd2f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.79983302000001
lat: 40.2490496
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000177
sculpt: sculpt.py
anchor:
  lon: -103.79983302000001
  lat: 40.2490496
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adeea2f92df359c0d36de415e31f44401517ec2b34f359c009258227e31f4440bc13a23234f359c07735d483dd1f444054eb58002ef359c0417e3672dd1f4440adeea2f92df359c0d36de415e31f4440
  bbox:
  - -103.8000609
  - 40.2489455
  - -103.7996811
  - 40.2491197
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000177 — US Post Office--Fort Morgan Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 9.5m. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Classical Federal square tan Flemish-bond brick post office, monumental pediment 4 columns front entrance, flat asphalt roof balustrade, granite steps, tall double-hung windows, Palladian side windows. Photo1 viewed.

## Match decision

Chosen GERS `fa8eb54a-f17e-44c4-9e34-b76e094bbd2f` v2, candidate #0, score 30.5, dist 9.5 m,
area 614.6 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 9.5m'].
Footprint problem: assumptive nearest 9.5m.
Anchor = footprint ring vertex-mean (-103.79983302000001, 40.2490496), never the NRHP point [-103.79994478799995, 40.249204520000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.1×19.0 m block on footprint axes (u at 179.6°,
   front at +v), flat roof, eave 6.2 m / total 7.4 m.
2. Openings/features: 5 front bays, 1 floor(s), rect windows, central door;
   features: portico,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.68, 0.5, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 86000177 US Post Office--Fort Morgan Main

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 3.5, footprint fit 3.5 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: monumental pedimented 4-column portico and balustrade undersized at facade edge; square flat-roof classical massing matches
footprintProblem: none
