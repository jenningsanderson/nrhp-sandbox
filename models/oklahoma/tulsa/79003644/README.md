---
nrhp_ref: '79003644'
name: Tribune Building
state: oklahoma
county: tulsa
city: Tulsa
address: 20 E. Archer St.
gers_id: 2a9a705b-db20-45c6-ac0a-bb26a13787ce
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99222865
lat: 36.15745593
eave_height_m: 19
total_height_m: 21
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003644
sculpt: sculpt.py
anchor:
  lon: -95.99222865
  lat: 36.15745593
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e8c17667cff57c02d3f709527144240d7a02fbd7dff57c0a806f5882c144240b06719f384ff57c057900b7327144240e652019c83ff57c04809b07e221442400e8c17667cff57c02d3f709527144240
  bbox:
  - -95.9924896
  - 36.1573027
  - -95.9919677
  - 36.1576091
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003644 — Tribune Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Tribune Building: five/six-story dark brick newspaper building, classical order with brick pilasters + paired windows, ground-floor round arches, stone cornice/belt courses, rooftop penthouse block (photo), flat roof.

## Match decision

Chosen GERS `2a9a705b-db20-45c6-ac0a-bb26a13787ce` v4, score 54.2, dist 1.3 m,
area 787.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 54.2 dist 1.3m area 787 name Tribune Lofts = reuse.
Anchor = footprint ring vertex-mean (-95.99222865, 36.15745593), never the NRHP point [-95.99195296099998, 36.15746019200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.6,21.61] v[-9.13,9.13] m on footprint axes
   (u at 23.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 19 m / total 21 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79003644 Tribune Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Tribune Building: five/six-story dark brick newspaper building, classical order with brick pilasters + paired windows, ground-floor round arches, stone cornice/belt courses, rooftop penthouse block (photo), flat roof. Model: 1. Massing: footprint-rooted rect u[-21.6,21.61] v[-9.13,9.13] m on footprint axes (u at 23.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 54.2, dist 1.3 m, area 787.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 54.2 dist 1.3m area 787 name Tribune Lofts = reuse. Anchor = footprint ring vertex-mean (-95.99222865, 36.15745593), never the NRHP point [-95.99195296099998, 36.15746019200003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Tribune Building: five/six-story dark brick newspaper building, classical order with brick pilasters + paired windows, ground-floor round arches, stone cornice/belt courses, rooftop penthouse block (photo), flat Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: pilaster; unsupported/generic: transom_sill, parapet); triangles 1476->1490, bbox [47.1, 22, 34.2]->[47.1, 22, 34.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
