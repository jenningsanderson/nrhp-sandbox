---
nrhp_ref: '80003294'
name: Berry, James E., House
state: oklahoma
county: payne
city: Stillwater
address: 502 S. Duck St.
gers_id: 0611b338-a939-4d68-95f1-3ff4232c6546
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, nearest rejected oversize
lon: -97.06305608
lat: 36.11625757
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003294
sculpt: sculpt.py
anchor:
  lon: -97.06305608
  lat: 36.11625757
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000044071335074458c0abfaa6fadf0e4240dfcbd82b074458c0273e2df5e20e4240d7a0d4030b4458c0aaee3614e30e4240717ca30c0b4458c099ebd918e00e424044071335074458c0abfaa6fadf0e4240
  bbox:
  - -97.0631744
  - 36.1162103
  - -97.0629377
  - 36.1163049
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
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, nearest rejected oversize
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003294 — Berry, James E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held, nearest rejected oversize. No judge scores claimed; awaiting independent judge.

## Evidence

Berry House picturesque two-story rectangular wood-frame lapped siding, three Tuscan columns front supporting upper story separated by belt course, double-hipped roof, three low dormers (front + each side), corner bay. Text read, exterior photo viewed.

## Match decision

Chosen GERS `0611b338-a939-4d68-95f1-3ff4232c6546` v4, score 11.8, dist 28.2 m,
area 212.1 m², sources ['Microsoft ML Buildings']. nearest 982m2/24x51m rejected as wrong building; 212.1m2 21x10m at 28.2m is only house-scale candidate - identity_held.
Anchor = footprint ring vertex-mean (-97.06305608, 36.11625757), never the NRHP point
(-97.06264387299996, 36.11639011500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.1×10.1 m block on footprint axes
   (u at 178.9°, front at +v bearing 270°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest rejected oversize") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003294 Berry, James E., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest rejected oversize
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Berry House picturesque two-story rectangular wood-frame lapped siding, three Tuscan columns front supporting upper story separated by belt course, double-hipped roof, three low dormers (front + each side), corner bay. Text read, exterior photo viewed. Model: 1. Massing: footprint-rooted 21.1×10.1 m block on footprint axes (u at 178.9°, front at +v bearing 270°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 11.8, dist 28.2 m, area 212.1 m², sources ['Microsoft ML Buildings']. nearest 982m2/24x51m rejected as wrong building; 212.1m2 21x10m at 28.2m is only house-scale candidate - identity_held. Anchor = footprint ring vertex-mean (-97.06305608, 36.11625757), never the NRHP point (-97.0626438729999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest rejected oversize
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Berry House picturesque two-story rectangular wood-frame lapped siding, three Tuscan columns front supporting upper story separated by belt course, double-hipped roof, three low dormers (front + each side), corner bay. Text read, exterior photo viewed. Berry House picturesque two-story rectangular wood-frame lapped Stage-5 fix components: dormer (evidence-supported: dormer; unsupported/generic: none); triangles 710->726, bbox [22.3, 10.2, 12.3]->[22.3, 10.2, 12.3] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
