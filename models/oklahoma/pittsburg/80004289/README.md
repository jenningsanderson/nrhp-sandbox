---
nrhp_ref: '80004289'
name: McAlester House
state: oklahoma
county: pittsburg
city: McAlester
address: 14 E. Smith Ave.
gers_id: ac6bb5c3-d1ea-4390-8a5e-fd291927fb34
overture_version: 2
status: finished
held_reason: null
lon: -95.76088475
lat: 34.95576113
eave_height_m: 7.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004289
sculpt: sculpt.py
anchor:
  lon: -95.76088475
  lat: 34.95576113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e667d949b3f057c03fae68ce557a4140aa6395d2b3f057c06ac3bc22537a4140c99c1d5fb1f057c0b2eb83d1517a41403b2d89fdaff057c0afb9feb8587a4140bdace4beb0f057c0c6850321597a41405dfa97a4b2f057c0df0f898c587a4140b0b03b38b3f057c0eb611ee8577a4140809fcc9ab3f057c07b9807fa557a4140e667d949b3f057c03fae68ce557a4140
  bbox:
  - -95.7609755
  - 34.9556219
  - -95.7607416
  - 34.955845
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 80004289 — McAlester House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

McAlester House: two-story Queen Anne Victorian, square peak-roof tower gables with fish-scale shingles, stained-glass windows, large three-sided/wraparound veranda (photo: deep porch on posts with railing across front/side), steep cross-gable roofs, brick chimney, connected single-story earlier house/breezeway.

## Match decision

Chosen GERS `ac6bb5c3-d1ea-4390-8a5e-fd291927fb34` v2, score 90.0, dist 0.0 m,
area 340.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90.0 point-in-footprint area 340.1, margin 78; footprint includes house+veranda.
Anchor = footprint ring vertex-mean (-95.76088475, 34.95576113), never the NRHP point [-95.76092352299997, 34.95566928400007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.99,11.6] v[-9.92,6.29] m on footprint axes
   (u at 71.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 11.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80004289 McAlester House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: McAlester House: two-story Queen Anne Victorian, square peak-roof tower gables with fish-scale shingles, stained-glass windows, large three-sided/wraparound veranda (photo: deep porch on posts with railing across front/side), steep cross-gable roofs, brick chimney, connected single-story earlier house/breezeway. Model: 1. Massing: footprint-rooted rect u[-12.99,11.6] v[-9.92,6.29] m on footprint axes (u at 71.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 340.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90.0 point-in-footprint area 340.1, margin 78; footprint includes house+veranda. Anchor = footprint ring vertex-mean (-95.76088475, 34.95576113), never the NRHP point [-95.76092352299997, 34.95566928400 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
