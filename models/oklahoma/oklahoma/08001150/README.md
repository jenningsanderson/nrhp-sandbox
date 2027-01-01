---
nrhp_ref: 08001150
name: Kivlehen House
state: oklahoma
county: oklahoma
city: Edmond
address: 525 N. Jackson St.
gers_id: 08760db4-fcf4-40b4-909c-1f2ff0d30b54
overture_version: 4
status: finished
held_reason: null
lon: -97.47744472
lat: 35.65934135
eave_height_m: 7.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001150
sculpt: sculpt.py
anchor:
  lon: -97.47744472
  lat: 35.65934135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000283163658f5e58c0f72cbe5763d44140ffa0e4c48d5e58c0744ea21463d44140dbe10a838d5e58c090f9804067d44140cfd1f4238f5e58c012d89c8367d44140283163658f5e58c0f72cbe5763d44140
  bbox:
  - -97.4775022
  - 35.6592737
  - -97.4773872
  - 35.659409
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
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

# 08001150 — Kivlehen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Two-and-half-story Colonial Revival clapboard house about 36x45 ft including porch, cross-gable asphalt roof, center front cross gable, gabled dormers, full-facade porch under dropped hip roof, square columns, round-arch porch entry, oriel and paired/triple 1/1 windows. Mapillary not used.

## Match decision

Chosen GERS `08760db4-fcf4-40b4-909c-1f2ff0d30b54` v4, score 90.0, margin 60.0 over next coordinator candidate, dist 0.0 m, area 127.7 m2, Overture name
null, sources ["Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.47744472, 35.65934135), never the NRHP point
([-97.47740410799997, 35.65935807300008]). Identity/evidence flags: identity confident.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9 x 8.9 m frame at -95.7 degrees
   (footprint fill 1.00), roof/massing form `house_colonial` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.88, 0.86, 0.8, 1], roof [0.32, 0.31, 0.32, 1], accent [0.55, 0.3, 0.24, 1], texture `clapboard`.
Heights eave 7.2 m / total 10.2 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

## Judge reviews

# Judge — 08001150 Kivlehen House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-and-half-story Colonial Revival clapboard house about 36x45 ft including porch, cross-gable asphalt roof, center front cross gable, gabled dormers, full-facade porch under dropped hip roof, square columns, round-arch porch entry, oriel and paired/triple 1/1 windows. Model: 1. Massing: footprint-rooted 13.9 x 8.9 m frame at -95.7 degrees (footprint fill 1.00), roof/massing form `house_colonial` from the evidence above. 2. Openings/features: 5-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porc Match: score 90.0, margin 60.0 over next coordinator candidate, dist 0.0 m, area 127.7 m2, Overture name null, sources ["Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.47744472, 35.65934135), never the NRHP point ([-97.4 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
