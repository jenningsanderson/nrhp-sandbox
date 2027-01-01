---
nrhp_ref: '01000657'
name: The "Y" Chapel of Song
state: oklahoma
county: oklahoma
city: Edmond
address: 100 N. University; on the campus of the University of Central Oklahoma
gers_id: 7cc48811-1f37-40d2-be5e-33068081f9e3
overture_version: 2
status: finished
held_reason: null
lon: -97.47354082
lat: 35.6554984
eave_height_m: 1.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000657
sculpt: sculpt.py
anchor:
  lon: -97.47354082
  lat: 35.6554984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000323619fa4c5e58c0ffed0d19ead3414007c20424505e58c05eae8f98ead34140a1cbe550505e58c0d1d10550e7d34140a81ec4294e5e58c0a8c821e2e6d341404f04711e4e5e58c038d1f8cfe4d341407f74a03d4d5e58c0a3b5fd86e4d34140323619fa4c5e58c0ffed0d19ead34140
  bbox:
  - -97.4736521
  - 35.6554116
  - -97.4734483
  - 35.6555968
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000657 — The "Y" Chapel of Song

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF contact sheet viewed)

A-frame chapel with asphalt-shingle roof ending about 3 ft above grade, red-clay brick piers/buttresses, five stained-glass windows in a wall dormer on each side, narthex stained glass and rose window; nomination photos viewed. Mapillary not used.

## Match decision

Chosen GERS `7cc48811-1f37-40d2-be5e-33068081f9e3` v2, score 50.9, margin 32.2 over next coordinator candidate, dist 3.4 m, area 237.2 m2, Overture name
"Y Chapel", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.47354082, 35.65549840), never the NRHP point
([-97.47342465299994, 35.65543114500008]). Identity/evidence flags: identity confident; complex A-frame section simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2 x 16.1 m frame at 85.0 degrees
   (footprint fill 0.70), roof/massing form `aframe` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.62, 0.38, 0.28, 1], roof [0.28, 0.27, 0.28, 1], accent [0.25, 0.42, 0.52, 1], texture `brick`.
Heights eave 1.0 m / total 10.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

## Judge reviews

# Judge — 01000657 The \"Y\" Chapel of Song
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: A-frame roof to near grade, brick piers and stained-glass dormer windows read clearly; rose window simplified, footprint complex
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: A-frame chapel with asphalt-shingle roof ending about 3 ft above grade, red-clay brick piers/buttresses, five stained-glass windows in a wall dormer on each side, narthex stained glass and rose window; nomination photos viewed. Model: 1. Massing: footprint-rooted 17.2 x 16.1 m frame at 85.0 degrees (footprint fill 0.70), roof/massing form `aframe` from the evidence above. 2. Openings/features: 5-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/ Match: score 50.9, margin 32.2 over next coordinator candidate, dist 3.4 m, area 237.2 m2, Overture name "Y Chapel", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.47354082, 35.65549840), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
