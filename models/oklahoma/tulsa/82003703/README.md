---
nrhp_ref: '82003703'
name: Gillette-Tyrell Building
state: oklahoma
county: tulsa
city: Tulsa
address: 423 S. Boulder Ave.
gers_id: 4fb994b9-f724-471b-ae53-44dc579c7e1b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99102573
lat: 36.151419
eave_height_m: 14
total_height_m: 15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003703
sculpt: sculpt.py
anchor:
  lon: -95.99102573
  lat: 36.151419
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b89ad07f6aff57c0e2676d6468134240e4480ca771ff57c0af946588631342408044b86e6fff57c05496d7005b1342408936114768ff57c08869dfdc5f134240b89ad07f6aff57c0e2676d6468134240
  bbox:
  - -95.9913118
  - 36.1512147
  - -95.9907396
  - 36.1516233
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

# 82003703 — Gillette-Tyrell Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Gillette-Tyrell / Pythian Building: 3 stories+basement, 5 bays wide x 7 long, early zigzag Art Deco, intended base of unbuilt 13-story tower, ground-floor arches, vertical piers with paired windows, irregular parapet tops/column extensions, flat roof; photo looking NE.

## Match decision

Chosen GERS `4fb994b9-f724-471b-ae53-44dc579c7e1b` v3, score 90.0, dist 0.0 m,
area 1329.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 1329 Overture name Pythian Building = same building.
Anchor = footprint ring vertex-mean (-95.99102573, 36.15141900), never the NRHP point [-95.99105401099996, 36.151354516000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.34,21.35] v[-15.62,15.63] m on footprint axes
   (u at 22.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 14 m / total 15 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003703 Gillette-Tyrell Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Gillette-Tyrell / Pythian Building: 3 stories+basement, 5 bays wide x 7 long, early zigzag Art Deco, intended base of unbuilt 13-story tower, ground-floor arches, vertical piers with paired windows, irregular parapet tops/column extensions, flat roof; photo looking NE. Model: 1. Massing: footprint-rooted rect u[-21.34,21.35] v[-15.62,15.63] m on footprint axes (u at 22.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1329.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 1329 Overture name Pythian Building = same building. Anchor = footprint ring vertex-mean (-95.99102573, 36.15141900), never the NRHP point [-95.99105401099996, 36.15135451600 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Gillette-Tyrell / Pythian Building: 3 stories+basement, 5 bays wide x 7 long, early zigzag Art Deco, intended base of unbuilt 13-story tower, ground-floor arches, vertical piers with paired windows, irregular parapet tops/column extensions, flat roof; photo looking Stage-5 fix components: tower, parapet, pilaster, transom_sill (evidence-supported: tower, parapet; unsupported/generic: pilaster, transom_sill); triangles 1004->1058, bbox [51.6, 14.6, 45.5]->[51.6, 15.5, 45.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
