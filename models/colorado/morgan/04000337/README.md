---
nrhp_ref: 1048799
name: Trail School, Old
state: colorado
county: morgan
city: Wiggins
address: 421 High St.
gers_id: 9a689212-281a-4967-a4a1-2ff7fe5d24d0
overture_version: 1
status: finished
held_reason: null
lon: -104.0723117
lat: 40.2259341
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000337
sculpt: sculpt.py
anchor:
  lon: -104.0723117
  lat: 40.2259341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000073aff1ba0045ac06f13494fec1c4440d1aa3bbba1045ac01c15ee4bec1c4440ddcb22b9a1045ac07033260eea1c4440135be619a0045ac059f15712ea1c4440073aff1ba0045ac06f13494fec1c4440
  bbox:
  - -104.0723713
  - 40.2258928
  - -104.0722718
  - 40.2259616
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000337 — Trail School, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; reassigned by size; assumptive 13.2m. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Rectangular 20x24ft school projecting front-gable vestibule, concrete/cinderblock foundation, horizontal wood drop siding, 1/1 sash, brick ridge chimney, glazed vestibule door stoop, gable sign. Photo1 viewed: white schoolhouse. REJECT top long 83m2 candidate; 64m2 candidate size fits.

## Match decision

Chosen GERS `9a689212-281a-4967-a4a1-2ff7fe5d24d0` v1, candidate #1, score 26.8, dist 13.2 m,
area 63.9 m², name None, sources ['OpenStreetMap'], evidence ['dist 13.2m'].
Footprint problem: reassigned by size; assumptive 13.2m.
Anchor = footprint ring vertex-mean (-104.0723117, 40.2259341), never the NRHP point [-104.07224214099995, 40.22607799800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.3×6.1 m block on footprint axes (u at 0.4°,
   front at +v), gable roof, eave 3.4 m / total 5.4 m.
2. Openings/features: 2 front bays, 1 floor(s), rect windows, central door;
   features: porch,chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.45, 0.4, 0.38, 1],
   texture wood. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 04000337 Trail School, Old

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3.5, materials/color 4, footprint fit 3.5 (mean 3.50)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: windows oversized and vestibule glazing/sign simplified; small white gabled schoolhouse with projecting vestibule/chimney matches
footprintProblem: none
