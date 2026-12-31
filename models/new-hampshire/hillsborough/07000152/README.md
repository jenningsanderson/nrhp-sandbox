---
nrhp_ref: 1835114
name: Woodbury, Levi, Homestead
state: new-hampshire
county: hillsborough
city: Francetown
address: 1 Main St.
gers_id: eda7579e-ab07-40ee-9203-4b428668a3ef
overture_version: 2
status: finished
lon: -71.81299976666666
lat: 42.9872293
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000152
sculpt: sculpt.py
anchor:
  lon: -71.81299976666666
  lat: 42.9872293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a27fdd4408f451c04f63d6e65a7e4540cd32d5dd06f451c0a8c244285b7e4540850daa6807f451c021567f84617e45404fda0a5009f451c08102942b617e4540ba90fde208f451c04e017a2b5c7e4540c610a56208f451c095f5f6425c7e4540a27fdd4408f451c04f63d6e65a7e4540
  bbox:
  - -71.8130684
  - 42.9871491
  - -71.8129191
  - 42.987351
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000152 — Woodbury, Levi, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

Levi Woodbury Homestead: east-facing 2-story hip-roof main house 5x3 bays, granite foundation, clapboards, 12/12 sash with blinds, pedimented main entrance, brick chimney each hip slope; appended north 1.5-story 5x6-bay wing, gable roof, two brick chimneys on east slope. Photo 1 viewed (east facade, main left, wing right). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 6.0 m / total 8.8 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `eda7579e-ab07-40ee-9203-4b428668a3ef` v2, score 90.0, dist 0.0 m,
area 192.3 m², sources OpenStreetMap, Microsoft ML Buildings. confident: point-in-footprint score 90, 192.3m2, 21.6m N-S house+wing; footprint name is current cafe use, form/position match. North 301.8m2 candidate is 1979 barn, rejected. Outline west notch vs nomination flush wing flagged; split main/wing at u=1.5 from photo proportions.
Anchor = footprint ring vertex-mean (-71.8129998, 42.9872293), never the NRHP point
(-71.81296703399994, 42.98728312500003).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 97.2°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 07000152 Woodbury, Levi, Homestead
Judge agent: separate judge
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Make all four chimneys brick-red (now near-black) and complete wing 5-bay/upper-window rhythm with blinds.
footprintProblem: none
East-facing 2-story hip-roof main house with appended 1.5-story gabled north wing matches photo 1 proportions and total 21.6 m length.
Main 5-bay facade with centered pedimented entrance is correct; wing shows only four windows plus door and side elevations are short of documented bays, blinds absent.
Hip/gable roofs, entrance entablature, steps and four chimney positions present; chimney color and wing slope placement weaken silhouette.
White clapboard texture and dark asphalt roof correct; granite foundation band dark rather than gray.
Point-in-footprint match; west-notch/flush-wing discrepancy and inferred main/wing split noted, footprintProblem none.
