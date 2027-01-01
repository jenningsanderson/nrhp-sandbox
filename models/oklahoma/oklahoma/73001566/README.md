---
nrhp_ref: '73001566'
name: Harn House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: NE 17th St. and Stiles
gers_id: 742e2a79-5e42-4f08-a35b-976a43306ff9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50694735
lat: 35.48653696
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001566
sculpt: sculpt.py
anchor:
  lon: -97.50694735
  lat: 35.48653696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000cb1aab83726058c0a0a52bd846be4140848252b4726058c088635ddc46be414096d63acc726058c0cb3049c043be414043f28414726058c0e97706b243be414001310917726058c084e0a76043be4140792288f3706058c03dec2a4943be4140a88f1bd9706058c04774cfba46be41406d18aa07716058c02f3201bf46be4140fcbb8800716058c07035fcb847be4140d89dee3c716058c0edb204be47be4140a2e6502b716058c0bc0e8b074abe4140011a0005726058c0f2c528194abe414007640a31726058c045c4831c4abe414072bb3c42726058c04ce94fd147be4140905e1e7c726058c035a781d547be4140cb1aab83726058c0a0a52bd846be4140
  bbox:
  - -97.5070067
  - 35.4864284
  - -97.5068877
  - 35.4866367
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001566 — Harn House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1905 Harn House, two-story frame farmhouse, subdued Victorian lap siding+shingles, minimum ornament on porch railings/upstairs balcony/cornices, six rooms first floor, finished attic. Photo viewed (rotated): gabled frame house, porch/balcony, chimneys.

Cache: `cache-ok7-5/73001566-Text.pdf` + `73001566-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 742e2a79-5e42-4f08-a35b-976a43306ff9 v2, score 39.9, dist 0.1m, area 186m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.1m'], margin 23.5 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.50694735, 35.48653696), never the NRHP point
(-97.50698440599996, 35.48644110400005). Model frame u at 87.2°, model 22.7×10.3 m
centred (-0.4, -0.3) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.2 m from nomination
stories/dimensions and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.5, 0.42, 0.34, 1], texture clapboard.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 73001566 Harn House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1905 Harn House, two-story frame farmhouse, subdued Victorian lap siding+shingles, minimum ornament on porch railings/upstairs balcony/cornices, six rooms first floor, finished attic. Photo viewed (rotated): gabled frame house, porch/balcony, chimneys. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 742e2a79-5e42-4f08-a35b-976a43306ff9 v2, score 39.9, dist 0.1m, area 186m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.1m'], margin 23.5 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.50694735, 35.48653696), never the NRHP point ( Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1905 Harn House, two-story frame farmhouse, subdued Victorian lap siding+shingles, minimum ornament on porch railings/upstairs balcony/cornices, six rooms first floor, finished attic. Photo viewed (rotated): gabled frame house, porch/balcony, chimneys. Cache: `cache-ok7-5/73001566-Text.pdf` + `73001566-Photos.pdf` Stage-5 fix components: porch_gable, balcony (evidence-supported: porch_gable, balcony; unsupported/generic: none); triangles 928->1044, bbox [13.7, 9.8, 24.0]->[13.7, 9.8, 24.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
