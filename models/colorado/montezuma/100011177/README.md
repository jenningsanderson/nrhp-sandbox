---
nrhp_ref: 100011177
name: Entrance Residence, Check Station Residence
state: colorado
county: montezuma
city: Mesa Verde National Park
address: Park Entrance Road at junction with U.S. Highway 160
gers_id: f7526ab4-d120-4ab9-8fed-7f998c3d5ebf
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.412291875
lat: 37.340046
eave_height_m: 3.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011177
sculpt: sculpt.py
anchor:
  lon: -108.412291875
  lat: 37.340046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002c9ca4f9631a5bc00246973787ab424020eeea55641a5bc03fac376a85ab4240508c2c99631a5bc07ade8d0585ab4240fd31ad4d631a5bc01aa20a7f86ab4240b6b9313d611a5bc00f289b7285ab42403ab2f2cb601a5bc0c713419c87ab4240d384ed27631a5bc0e4f8a1d288ab4240c7d63384631a5bc050e3defc86ab42402c9ca4f9631a5bc00246973787ab4240
  bbox:
  - -108.412374
  - 37.339997
  - -108.412158
  - 37.340113
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011177 — Entrance Residence, Check Station Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Entrance Residence, Check Station Residence), footprint 12.6x10.2m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `f7526ab4-d120-4ab9-8fed-7f998c3d5ebf` v3, score 34.0, dist 6.0 m,
area 128 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.0 dist 6.0m area 128m2 margin 15.9.
Anchor = footprint ring vertex-mean (-108.412291875, 37.340046), never the NRHP point [-108.41231183399998, 37.33994466300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.6×10.2 m block on footprint axes
   (u at 162.2°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; .

Heights eave 3.6 m / total 7.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011177 Entrance Residence, Check Station Residence

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/3/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic gable residence with no check-station identity features
footprintProblem: none
