---
nrhp_ref: 13000577
name: Cliff Theater
state: colorado
county: yuma
city: Wray
address: 420 Main St.
gers_id: 6952abfa-605a-4282-9975-45ee939ebf65
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.22164832000001
lat: 40.07739452
eave_height_m: 7.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000577
sculpt: sculpt.py
anchor:
  lon: -102.22164832000001
  lat: 40.07739452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a28ed8382c8e59c041af8916ea094440217dee5f348e59c005f3fc0eea094440a4ffe55a348e59c0a972350de50944403d6aa7412c8e59c02cf52c08e5094440a28ed8382c8e59c041af8916ea094440
  bbox:
  - -102.2219467
  - 40.077302
  - -102.2214491
  - 40.0774563
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000577 — Cliff Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1949-50 rectangular theater 2-story west facade Permastone/stucco sand/terra-cotta, 1-story auditorium east shed metal roof, neon canopied marquee, recessed glass doors poster cases, inset 2nd casements. Photos not digitized.

## Match decision

Chosen GERS `6952abfa-605a-4282-9975-45ee939ebf65` v1, candidate #0, score 115.0, dist 0.0 m,
area 721.7 m², name Cliff Theater, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Cliff Theater'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.22164832000001, 40.07739452), never the NRHP point [-102.22183406899995, 40.07733066900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.4×17.1 m block on footprint axes (u at 0.1°,
   front at +v), shed roof, eave 7.8 m / total 9.2 m.
2. Openings/features: 3 front bays, 1 floor(s), rect windows, central door;
   features: marquee.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.82, 0.7, 0.55, 1] roof [0.45, 0.42, 0.4, 1],
   texture stucco/Permastone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 13000577 Cliff Theater

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 4.5 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 2-story Permastone facade, neon canopied marquee, recessed glass doors/poster cases not legible; reads as plain shed-roof auditorium block
footprintProblem: none
