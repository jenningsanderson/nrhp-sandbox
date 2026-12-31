---
nrhp_ref: 97001280
name: Stolte House
state: colorado
county: delta
city: Cedaredge
address: 1812 CO 65
gers_id: 3e4e329f-50d1-4461-bc7c-355a790962cb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.92277003333334
lat: 38.91733398333333
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001280
sculpt: sculpt.py
anchor:
  lon: -107.92277003333334
  lat: 38.91733398333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000573f36c90ffb5ac0adb0cf5268754340c415061b0dfb5ac000af2a56687543404db4f51d0dfb5ac021fd9bbc6d754340ab5736180ffb5ac063be17ba6d7543404c38f4160ffb5ac09995928a6b75434081bee3ca0ffb5ac07016e5886b754340573f36c90ffb5ac0adb0cf5268754340
  bbox:
  - -107.9228389
  - 38.9172462
  - -107.9226749
  - 38.9174114
publishable: false
footprint_problem: assumptive
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001280 — Stolte House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (west + south facades))

Two-story with attic, rock-faced ornamental concrete block unpainted, irregular plan about 3,150 sq ft, cross-gabled roof red fiberglass shingles, decorative white wood shingles in gable ends with 4/4 windows, typical 1/1 double-hung sash, first-floor bay toward north end of east wall, large open porch wrapping south and southwest/west with white fretwork brackets and balustrade.

## Match decision

ASSUMPTIVE nearest ≤25 m: score 18.3 at 21.7 m, margin 7.2; footprint 18.2×14.2 m includes wraparound porch. Smaller candidate at 28.9 m rejected as outbuilding/garage scale. Flagged.
Chosen GERS `3e4e329f-50d1-4461-bc7c-355a790962cb` v4, score 18.3, dist 21.7 m,
area 232 m², sources Microsoft ML Buildings, Overture height 5.698202133178711.
Anchor = footprint ring vertex-mean (-107.92277003333334, 38.91733398333333), never the NRHP point [-107.92302972899995, 38.91748101600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.2×14.2 m block (u at -89.8°, front E), 2-story cross-gable block.
2. Openings/features: regular 1/1 sash, gable windows, east bay.
3. Refinement: wraparound porch columns/rail, white gable bands.

Heights eave 6.2 m / total 10.0 m — Eave 6.2m/total 10.0m photo; Overture 5.70m close to eave.
Gaps/inference: Irregular plan simplified to footprint rectangle. Mapillary not used.

## Judge reviews

# Independent judge — delta/97001280

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Irregular plan rectangularised, red roof and ornamental concrete-block texture/fretwork porch not reproduced.
footprintProblem: assumptive nearest; porch included in outline
Pass bar: mean>=3.5, no category<3, footprint>=3.
