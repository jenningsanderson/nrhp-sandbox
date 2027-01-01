---
nrhp_ref: '84003064'
name: Jackson County Courthouse
state: oklahoma
county: jackson
city: Altus
address: Main St. and Broadway
gers_id: 6ff1ce7e-7359-4ac6-ba4c-3534dbfe7a6f
overture_version: 2
status: finished
held_reason: null
lon: -99.33470222
lat: 34.63836584
eave_height_m: 12.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003064
sculpt: sculpt.py
anchor:
  lon: -99.33470222
  lat: 34.63836584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002775b80c6ed558c015d56c2fb351414006cb225e68d558c063a0c618b35141400cd0115468d558c01edbd726ba5141402d7aa7026ed558c0d00f7e3dba5141402775b80c6ed558c015d56c2fb3514140
  bbox:
  - -99.3348419
  - 34.6382781
  - -99.3344927
  - 34.6384961
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003064 — Jackson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1910 three-story simplified Neoclassical courthouse, ground floor rough-cut red granite, upper smooth fitted stone, dome removed 1920s, monumental west portico paired Ionic columns, false balcony on curved brackets above front door, projecting metal cornice modillions/dentils, low parapet, modern metal/glass windows. Photo viewed (west front). Boundary-increase ref 08000901 is same building/GERS, not sculpted separately.

## Match decision

Chosen GERS `6ff1ce7e-7359-4ac6-ba4c-3534dbfe7a6f` v2, score 90.0, dist 0.0 m,
area 756.0 m², Overture height 10.581537246704102, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in area 756 h10.58, margin 90; duplicate GERS with 08000901 flagged, sculpted once here. Anchor = footprint ring vertex-mean (-99.33470222, 34.63836584), never the NRHP point [-99.33461216299997, 34.63848318700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.0×24.1 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): paired Ionic columns with capitals/bases, entablature + dentils, bracketed false balcony with rail, ground side windows; granite base band lowered. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 12.2 m / total 13.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 84003064 Jackson County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2.5/3/4.5 = 3.20
Verdict: HELD
Largest discrepancy: monumental west portico paired Ionic columns, pediment and false balcony barely read; dark granite base band over-strong, windows sparse.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story stone block, low parapet/cornice and footprint exact; dome correctly absent (removed 1920s). Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: no dome/spire invented; windows regular but sparse; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3/4.5 = 3.50
Verdict: PASS
Largest discrepancy: paired Ionic portico/balcony now read; granite base toned, massing still plain.
footprintProblem: none
