---
nrhp_ref: '98001148'
name: Sand Springs Power Plant
state: oklahoma
county: tulsa
city: Sand Springs
address: 221 S. Main St.
gers_id: c2d8eeea-0b71-4010-ad37-ebf6bf22c814
overture_version: 2
status: finished
held_reason: null
lon: -96.10944541
lat: 36.13388213
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001148
sculpt: sculpt.py
anchor:
  lon: -96.10944541
  lat: 36.13388213
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000678cc525fd0658c07380608e1e1142409eae939ff90658c085bd3f941e114240928daca1f90658c00cf1fe2e221142400a3a1048f80658c0cb2f833122114240f2f7414cf80658c0686b8ebd28114240d7e2aeb9fe0658c0d9b0a6b22811424078c36cb8fe0658c0875c5fda261142406e1393dc060758c03a63f3cc2611424002d369dd060758c0c817a36428114240b4d3c55c080758c009d91e62281142402b35d659080758c00cbdb4972311424072db638e0a0758c0b8be599423114240e93c748b0a0758c06d7b71981e1142404d0a3dac010758c05034b4a61e11424082aad1ab010758c056c9117c1d114240d2ccee24fd0658c0fdc5c7821d114240678cc525fd0658c07380608e1e114240
  bbox:
  - -96.1100193
  - 36.1337123
  - -96.1089039
  - 36.1340558
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001148 — Sand Springs Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Sand Springs Power Plant: industrial brick complex, one-story 1911 section rising west-to-east to two/three-story additions by 1935, three-story gabled monitor-roofed addition NE, large industrial sash, flat/gabled roofs; photo north/west elevations.

## Match decision

Chosen GERS `c2d8eeea-0b71-4010-ad37-ebf6bf22c814` v2, score 90.0, dist 0.0 m,
area 2919.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 2920; complex footprint, stepped industrial masses modelled.
Anchor = footprint ring vertex-mean (-96.10944541, 36.13388213), never the NRHP point [-96.10925687799994, 36.13397445800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-51.59,48.67] v[-18.77,19.01] m on footprint axes
   (u at 0.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 9 m / total 12 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 98001148 Sand Springs Power Plant
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Sand Springs Power Plant: industrial brick complex, one-story 1911 section rising west-to-east to two/three-story additions by 1935, three-story gabled monitor-roofed addition NE, large industrial sash, flat/gabled roofs; photo north/west elevations. Model: 1. Massing: footprint-rooted rect u[-51.59,48.67] v[-18.77,19.01] m on footprint axes (u at 0.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2919.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 2920; complex footprint, stepped industrial masses modelled. Anchor = footprint ring vertex-mean (-96.10944541, 36.13388213), never the NRHP point [-96.10925687799994, 36.133 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: footprint complex: (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Sand Springs Power Plant: industrial brick complex, one-story 1911 section rising west-to-east to two/three-story additions by 1935, three-story gabled monitor-roofed addition NE, large industrial sash, flat/gabled roofs; photo north/west Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 562->568, bbox [100.7, 16.0, 36.1]->[100.7, 16.0, 36.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
