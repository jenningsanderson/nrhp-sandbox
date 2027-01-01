---
nrhp_ref: '75001574'
name: Tulsa Municipal Building
state: oklahoma
county: tulsa
city: Tulsa
address: 124 E. 4th St.
gers_id: 265d68c5-2356-4008-b877-3e4afa8154d3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.9884454
lat: 36.15295714
eave_height_m: 17
total_height_m: 18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001574
sculpt: sculpt.py
anchor:
  lon: -95.9884454
  lat: 36.15295714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000019726c3d43ff57c0dd0a6135961342402387e35446ff57c09c97d41a94134240bf96fcf444ff57c0bd38f1d58e134240e00ca3c53eff57c0a95f330a9313424044fd892540ff57c088be164f9813424019726c3d43ff57c0dd0a613596134240
  bbox:
  - -95.9886677
  - 36.1527965
  - -95.9882063
  - 36.1530856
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

# 75001574 — Tulsa Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Tulsa Municipal Building / Old City Hall: classical stone block, photo night north front - tall fluted Ionic columns across principal elevation, MUNICIPAL BUILDING inscribed on cornice above capitals (lettering not modelled), regular tall windows between columns, flat roof/parapet, rusticated lower level. Text PDF also contains Veasey material prepended; municipal description + photos used.

## Match decision

Chosen GERS `265d68c5-2356-4008-b877-3e4afa8154d3` v4, score 90.0, dist 0.0 m,
area 710.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 710, Overture name Old City Hall exact reuse; Atlas/Mid-Continent neighbours rejected.
Anchor = footprint ring vertex-mean (-95.98844540, 36.15295714), never the NRHP point [-95.98855873499997, 36.15294896800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-18.43,18.45] v[-11.59,7.73] m on footprint axes
   (u at 22.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 17 m / total 18 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 75001574 Tulsa Municipal Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Tulsa Municipal Building / Old City Hall: classical stone block, photo night north front - tall fluted Ionic columns across principal elevation, MUNICIPAL BUILDING inscribed on cornice above capitals (lettering not modelled), regular tall windows between columns, flat roof/parapet, rusticated lower level. Text PDF also contains Veasey material prepended; municipal description + photos used. Model: 1. Massing: footprint-rooted rect u[-18.43,18.45] v[-11.59,7.73] m on footprint axes (u at 22.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 710.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 710, Overture name Old City Hall exact reuse; Atlas/Mid-Continent neighbours rejected. Anchor = footprint ring vertex-mean (-95.98844540, 36.15295714), never the NRHP point [- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Tulsa Municipal Building / Old City Hall: classical stone block, photo night north front - tall fluted Ionic columns across principal elevation, MUNICIPAL BUILDING inscribed on cornice above capitals (lettering not modelled), regular tall windows between columns, flat roof/parapet, rusticated lower level. Text PDF Stage-5 fix components: parapet, sign, pilaster, transom_sill (evidence-supported: parapet, sign; unsupported/generic: pilaster, transom_sill); triangles 1678->1694, bbox [41.9, 17.6, 33.0]->[41.9, 17.6, 33.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
