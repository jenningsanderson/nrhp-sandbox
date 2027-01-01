---
nrhp_ref: '83002139'
name: St. John Vianney Training School for Girls
state: oklahoma
county: tulsa
city: Tulsa
address: 4001 E. 101st St.
gers_id: d6889eee-d93d-415e-9ac8-b24c4dc57e1e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 90 point-in-footprint but area only 376
  - footprint is a fragment of the large school complex, too-small/complex identity_held;
  central tower block modelled within frame. Awaiting independent judge.'
lon: -95.9373183
lat: 36.01788018
eave_height_m: 12
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002139
sculpt: sculpt.py
anchor:
  lon: -95.9373183
  lat: 36.01788018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007ddcc886fffb57c0560f98874c0242403c044477fffb57c0d62eb7c546024240a8da13c9fcfb57c0356502d9460242400e164ed2fcfb57c06f7143424a024240c79dd2c1fafb57c0e6e95c514a024240a33a1dc8fafb57c097fe25a94c0242407ddcc886fffb57c0560f98874c024240
  bbox:
  - -95.9374711
  - 36.0177848
  - -95.93718
  - 36.0179645
publishable: false
footprint_problem: complex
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
    noted, iteration continues; identity_held: score 90 point-in-footprint but area
    only 376 - footprint is a fragment of the large school complex, too-small/complex
    identity_held; central tower block modelled within frame. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002139 — St. John Vianney Training School for Girls

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

St. John Vianney Training School: three-story red brick+limestone simplified Jacobethan Revival, T-plan east-west axis, central entrance tower with cross + arched openings, grouped sash windows, stone coping, chapel wing + gym/convent additions (complex); photo front facing NW + chapel wing.

## Match decision

Chosen GERS `d6889eee-d93d-415e-9ac8-b24c4dc57e1e` v4, score 90.0, dist 0.0 m,
area 375.9 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame.
Anchor = footprint ring vertex-mean (-95.93731830, 36.01788018), never the NRHP point [-95.93718781699994, 36.01795723200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.61,12.47] v[-10.31,9.11] m on footprint axes
   (u at 1.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 12 m / total 17 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002139 St. John Vianney Training School for Girls
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: St. John Vianney Training School: three-story red brick+limestone simplified Jacobethan Revival, T-plan east-west axis, central entrance tower with cross + arched openings, grouped sash windows, stone coping, chapel wing + gym/convent additions (complex); photo front facing NW + chapel wing. Model: 1. Massing: footprint-rooted rect u[-13.61,12.47] v[-10.31,9.11] m on footprint axes (u at 1.0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 375.9 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame. Anchor = footprint ring vertex-mean (-95.9373183 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: score 90 point-in-footprint but area only 376 - footprint is a fragment of the large school complex, too-small/complex identity_held; central tower block modelled within frame.
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: St. John Vianney Training School: three-story red brick+limestone simplified Jacobethan Revival, T-plan east-west axis, central entrance tower with cross + arched openings, grouped sash windows, stone coping, chapel wing + gym/convent additions (complex); photo front facing NW + chapel Stage-5 fix components: tower, arches, reveals (evidence-supported: tower, arches, reveals; unsupported/generic: none); triangles 530->650, bbox [26.5, 19.2, 18.2]->[26.5, 19.2, 18.2] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
