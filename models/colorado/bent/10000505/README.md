---
nrhp_ref: 10000505
name: Bent County High School
state: colorado
county: bent
city: Las Animas
address: 1214 Ambassador Thompson Blvd
gers_id: 0a9c838e-52aa-4122-b917-6fc6bd115ad1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.23229237999999
lat: 38.06564435
eave_height_m: 9.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000505
sculpt: sculpt.py
anchor:
  lon: -103.23229237999999
  lat: 38.06564435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000870a1f5be0ce59c0652ce45b690843401ccaf55be0ce59c038e801e2640843401de736e1dece59c038e801e264084340b2a60de2dece59c0d5ec815660084340d78bfc55dbce59c0ab6dd45460084340786cba54dbce59c09c7928c066084340c63ab077dace59c09c7928c066084340671b6e76dace59c027309dd66d084340f24a485ae0ce59c0e66e21d96d084340870a1f5be0ce59c0652ce45b69084340
  bbox:
  - -103.2324438
  - 38.0654398
  - -103.2320839
  - 38.0658523
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000505 — Bent County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; education-complex footprint 1221m2; modelled 1914 school text dims. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1914 Classical Revival high school approx 60x80ft 2-story+raised basement flat roof parapet, buff brick, 2-story portico center bay 4 Ionic columns+pilasters 14 steps cheek walls, uniform windows guttae lintels. Photos not digitized (PNG). Complex footprint.

## Match decision

Chosen GERS `0a9c838e-52aa-4122-b917-6fc6bd115ad1` v2, candidate #0, score 90.0, dist 0.0 m,
area 1220.8 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: education-complex footprint 1221m2; modelled 1914 school text dims.
Anchor = footprint ring vertex-mean (-103.23229237999999, 38.06564435), never the NRHP point [-103.23226118199995, 38.065546132000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.4×18.3 m block on footprint axes (u at 95.2°,
   front at +v), flat roof, eave 9.6 m / total 10.8 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: portico,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.64, 0.46, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 10000505 Bent County High School

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3.5, features 2, materials/color 3.5, footprint fit 2 (mean 2.90)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 2-story portico with 4 Ionic columns, pilasters and 14 cheek-wall steps absent; footprint is 1221m2 education complex vs modelled school
footprintProblem: too-big
