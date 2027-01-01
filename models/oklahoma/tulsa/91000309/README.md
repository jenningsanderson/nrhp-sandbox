---
nrhp_ref: '91000309'
name: McLean, B. W., House and Office
state: oklahoma
county: tulsa
city: Jenks
address: 123 E. A St.
gers_id: 73f16483-cbdf-4cd0-939d-5c1b5c5edae5
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 21.6m score 18.4 area 90 north of point
  (photo toward N) - assumptive identity_held, footprint small vs house+porch; school
  centre candidate rejected. Awaiting independent judge.'
lon: -95.9684877
lat: 36.02402375
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000309
sculpt: sculpt.py
anchor:
  lon: -95.9684877
  lat: 36.02402375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000311ddf83fcfd57c0372becb314034240311ddf83fcfd57c09268b8b7110342402c071feffafd57c09268b8b7110342407ad278d8fafd57c0372becb314034240311ddf83fcfd57c0372becb314034240
  bbox:
  - -95.9685373
  - 36.0239782
  - -95.9684354
  - 36.0240693
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 21.6m score 18.4 area 90 north
    of point (photo toward N) - assumptive identity_held, footprint small vs house+porch;
    school centre candidate rejected. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000309 — McLean, B. W., House and Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

B.W. McLean House and Office, Jenks: two-story white clapboard Folk Victorian house, side-gable roof, full-width front porch on posts, central door, sash windows, brick chimneys; photo toward north. Office/other structures separate.

## Match decision

Chosen GERS `73f16483-cbdf-4cd0-939d-5c1b5c5edae5` v4, score 18.4, dist 21.6 m,
area 89.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected.
Anchor = footprint ring vertex-mean (-95.96848770, 36.02402375), never the NRHP point [-95.96824952799994, 36.023860238000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-5.24,5.26] v[-4.46,4.7] m on footprint axes
   (u at 87.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.5 m / total 9.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 91000309 McLean, B. W., House and Office
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: B.W. McLean House and Office, Jenks: two-story white clapboard Folk Victorian house, side-gable roof, full-width front porch on posts, central door, sash windows, brick chimneys; photo toward north. Office/other structures separate. Model: 1. Massing: footprint-rooted rect u[-5.24,5.26] v[-4.46,4.7] m on footprint axes (u at 87.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 18.4, dist 21.6 m, area 89.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected. Anchor = footprint ring vertex-mean (-95.96848770 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 21.6m score 18.4 area 90 north of point (photo toward N) - assumptive identity_held, footprint small vs house+porch; school centre candidate rejected.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: B.W. McLean House and Office, Jenks: two-story white clapboard Folk Victorian house, side-gable roof, full-width front porch on posts, central door, sash windows, brick chimneys; photo toward north. Office/other structures Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 516->522, bbox [9.8, 9.8, 11.6]->[10.7, 9.8, 11.6] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
