---
nrhp_ref: '00000620'
name: Ardmore Carnegie Library
state: oklahoma
county: carter
city: Ardmore
address: 511 Stanley SW.
gers_id: 8ab0b683-b993-4748-b165-93ccdeb196bf
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Score 33.6 dist
  6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible,
  identity_held (score<34).'
lon: -97.13564188
lat: 34.17067532
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000620
sculpt: sculpt.py
anchor:
  lon: -97.13564188
  lat: 34.17067532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a026440aaf4858c048ff266fdb154140b2a5a20cb04858c0cb811e6adb15414017cad303b04858c07a394778d615414017cd6f3daf4858c0ce37a27bd61541402f0f3e39af4858c06417563bd41541402a86504aad4858c0c9529044d415414048e4164ead4858c0394ab956d615414078c773c7ac4858c0f8883d59d6154140dd02aed0ac4858c0a230838cdb15414006add1bcad4858c0b9725188db1541409b6ca8bdad4858c0a1e8cb1cdc15414035e61a0baf4858c0fbeb1516dc154140a026440aaf4858c048ff266fdb154140
  bbox:
  - -97.1357452
  - 34.1705393
  - -97.1355456
  - 34.1707798
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Score 33.6
    dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible,
    identity_held (score<34).'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000620 — Ardmore Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1905 Carnegie library cut to one story 1926: brown cast-stone, ~60x54 ft, flat parapeted roof, Craftsman pent over windows, four Ionic columns supporting entablature portico on north front, tripartite 1/1 window bays, 1941 south addition in matching stone. Photos viewed.

## Match decision

Chosen GERS `8ab0b683-b993-4748-b165-93ccdeb196bf` v2, score 33.6, dist 6.4 m,
area 405.2 m², sources OpenStreetMap, Microsoft ML Buildings. Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34).
Anchor = footprint ring vertex-mean (-97.13564188, 34.17067532), never the NRHP point
(-97.13549380399996, 34.17079941800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.5×18.2 m frame on footprint axes (u at -89.3°),
   roof/tower massing per nomination (flat).
2. Openings/features: 3-bay front / 3-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.6 m / total 5.4 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 00000620 Ardmore Carnegie Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1905 Carnegie library cut to one story 1926: brown cast-stone, ~60x54 ft, flat parapeted roof, Craftsman pent over windows, four Ionic columns supporting entablature portico on north front, tripartite 1/1 window bays, 1941 south addition in matching stone. Photos viewed. Model: 1. Massing: footprint-rooted 26.5×18.2 m frame on footprint axes (u at -89.3°), roof/tower massing per nomination (flat). 2. Openings/features: 3-bay front / 3-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as do Match: score 33.6, dist 6.4 m, area 405.2 m², sources OpenStreetMap, Microsoft ML Buildings. Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34). Anchor = footprint ring vertex-mean (-97.13564188, 34.17067532), never the NRHP point (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34).
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
