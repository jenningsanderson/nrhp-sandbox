---
nrhp_ref: '90002182'
name: Pleasant Valley School
state: oklahoma
county: payne
city: Stillwater
address: 1901 S. Sangre Rd.
gers_id: e7344844-2ff0-46e1-bdce-7079e99d6a6c
overture_version: 2
status: finished
held_reason: null
lon: -97.10465443
lat: 36.10069605
eave_height_m: 4.4
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90002182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90002182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90002182
sculpt: sculpt.py
anchor:
  lon: -97.10465443
  lat: 36.10069605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001620c0d8b14658c00833b78ce50c4240f2cddb7db34658c0f6f5d786e50c4240e090fc77b34658c01563aaaae10c4240cf424cd3b14658c027a089b0e10c42401620c0d8b14658c00833b78ce50c4240
  bbox:
  - -97.1047053
  - 36.1006368
  - -97.1046036
  - 36.1007553
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 90002182 — Pleasant Valley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

Pleasant Valley School 1899 one-room wood-frame National idiom, native stone foundation, rectangular symmetrical facade 24ft6in x 40ft6in, 23ft3in high, pedimented gable entry porch north, shed lean-to rear 1907, front-gable red cedar shingle roof, small ridge chimney south, bell cupola north with returned bell, tall narrow side windows. Text read, photo viewed.

## Match decision

Chosen GERS `e7344844-2ff0-46e1-bdce-7079e99d6a6c` v2, score 90.0, dist 0.0 m,
area 117.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90 area117.5 9x13m vs documented 7.5x12.3m + porch/lean-to.
Anchor = footprint ring vertex-mean (-97.10465443, 36.10069605), never the NRHP point
(-97.10462570199996, 36.10074505700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×9.0 m block on footprint axes
   (u at -89.4°, front at +v bearing 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 4.4 m / total 7.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

## Judge reviews

# Judge — 90002182 Pleasant Valley School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Pleasant Valley School 1899 one-room wood-frame National idiom, native stone foundation, rectangular symmetrical facade 24ft6in x 40ft6in, 23ft3in high, pedimented gable entry porch north, shed lean-to rear 1907, front-gable red cedar shingle roof, small ridge chimney south, bell cupola north with returned bell, tall narrow side windows. Text read, photo viewed. Model: 1. Massing: footprint-rooted 13.0×9.0 m block on footprint axes (u at -89.4°, front at +v bearing 0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 117.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90 area117.5 9x13m vs documented 7.5x12.3m + porch/lean-to. Anchor = footprint ring vertex-mean (-97.10465443, 36.10069605), never the NRHP point (-97.10462570199996, 36.10074505700004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
