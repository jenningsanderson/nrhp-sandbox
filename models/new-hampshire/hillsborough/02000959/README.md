---
nrhp_ref: 02000959
name: Smith, Gov. John Butler, House
state: new-hampshire
county: hillsborough
city: Hillsborough
address: 62 School St.
gers_id: 6792f1c4-476b-4e15-ae21-58ace525cec7
overture_version: 4
status: held
lon: -71.89579
lat: 43.1164751
eave_height_m: 8.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000959.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000959.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000959
sculpt: sculpt.py
anchor:
  lon: -71.89579
  lat: 43.1164751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000021054f2157f951c077103b53e88e45409df2e84658f951c017d4b7cce98e4540b51a12f758f951c03cdee4b7e88e4540da722ec555f951c00ef62686e48e4540e197fa7953f951c0d7187442e88e45408e57207a52f951c048c0e8f2e68e4540a7b393c151f951c09529e620e88e45403526c45c52f951c0ee409df2e88e4540772ff7c951f951c0b8cb7edde98e454099b7ea3a54f951c0aab5300bed8e454021054f2157f951c077103b53e88e4540
  bbox:
  - -71.896055
  - 43.116349
  - -71.895615
  - 43.116609
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000959 — Smith, Gov. John Butler, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1866 Italianate house enlarged 1891-92 by 2.5-story Queen Anne front (west) addition: buff brick/granite first story, clapboard above, slate complex roof with front gable + cross gable into conical-roofed 3-story corner turret (north), bow/oriel windows, stepped brick chimney, deep 1-story flat porch across north facade ending in porte-cochere; behind, 1866 block with belcast dormered mansard, gabled dormers, south porch. Photo 1 viewed looking northeast at west facade. Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 8.0 m / total 14.5 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `6792f1c4-476b-4e15-ae21-58ace525cec7` v4, score 90.0, dist 0.0 m,
area 441.5 m², sources Microsoft ML Buildings. confident: point-in-footprint, score 90, 441.5m2; plan shows front porch strip, main block and rear/south extensions matching house complex. Carriage house is separate candidate NE, not modelled.
Anchor = footprint ring vertex-mean (-71.8957900, 43.1164751), never the NRHP point
(-71.89594635199995, 43.116446788000076).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at -41.8°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.
5. Stage-5 fix (judge HELD 2.80): floating porch slab replaced by a grounded deep porch (deck, columns, rail, steps) ending in a taller hipped porte-cochere within the footprint strip; rear 1866 block remodelled as belcast mansard (steep slope + flat deck) with gabled dormers on back/side slopes; stepped brick chimney, three-sided oriel, granite/buff first story vs clapboard above differentiated. Regression/detail check: render viewed, window rhythm unchanged/regular, turret silhouette retained. Awaiting re-judge.

## Judge reviews

# Judge review — 02000959 Smith, Gov. John Butler, House
Judge agent: separate judge
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Replace oversized floating porch slab with documented deep porch/porte-cochere and remodel rear block as belcast mansard with gabled dormers.
footprintProblem: complex
Front Queen Anne block and conical corner turret are recognizable, but porch slab extends far beyond the house mass and rear 1866 block is a plain hip roof, not a dormered mansard.
Front/turret/side windows are regular but generic; bow/oriel treatment is a plain cylinder and bay rhythm does not capture the documented varied openings.
Stepped brick chimney reduced to a thin ridge box; porte-cochere, oriel detail and mansard dormer silhouette largely missing (dormers sit on hip slope).
Buff-brick texture covers all stories; documented granite/buff first story versus clapboard above is only hinted by a band.
Point-in-footprint confident match, but complex footprint/porch strip is over-extended in model bbox; footprintProblem complex.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Make the granite/buff first story vs clapboard above and the varied bow/oriel openings legible; both still read as flat generic bands/windows in render.
footprintProblem: complex
Improvement vs prior 2.80: grounded deep porch with columns/rail/steps ending in hipped porte-cochere replaces the floating slab, and the rear block is now a belcast mansard (steep slope + flat deck) with gabled dormers, stepped chimney and three-sided oriel.
Regression check vs stage 3: window rhythm regular, conical turret silhouette retained, no added complexity without evidence; mansard is still a hip-plus-deck approximation.
Held below 3.5 on openings/materials legibility within the complex footprint.
