---
nrhp_ref: '78002271'
name: Harwelden
state: oklahoma
county: tulsa
city: Tulsa
address: 2210 S. Main St.
gers_id: 29068549-6b9c-440f-aff6-0ba2cc7b2922
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.98791636
lat: 36.13200845
eave_height_m: 11
total_height_m: 15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002271
sculpt: sculpt.py
anchor:
  lon: -95.98791636
  lat: 36.13200845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000002ad1483a39ff57c0c629841fe61042406071dd3939ff57c065cd23dae9104240e84eb0ff3aff57c0f98cfadae9104240e84eb0ff3aff57c04287af65e810424041c527533bff57c04287af65e810424041c527533bff57c02a03626de7104240ed670cce3bff57c02a03626de71042404d874ecf3bff57c00aa1832ee110424042a0e9db38ff57c0e021d62ce110424042a0e9db38ff57c07ab2518ce210424030ed404239ff57c07ab2518ce2104240668dd54139ff57c097f3d60ae41042407e175bad38ff57c097f3d60ae41042407e175bad38ff57c0c629841fe61042402ad1483a39ff57c0c629841fe6104240
  bbox:
  - -95.9880255
  - 36.1318718
  - -95.9878343
  - 36.1321367
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002271 — Harwelden

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Harwelden 1923, four-story English/French eclectic mansion, dark brick with light stone trim, steep slate gables, prominent polygonal bay tower with tall grouped windows + balustrade + pyramidal/gable cap at front corner, arched entrance, mullioned casements; photos front ESE + back from W.

## Match decision

Chosen GERS `29068549-6b9c-440f-aff6-0ba2cc7b2922` v2, score 107.3, dist 0.0 m,
area 413.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 107.3 point-in-footprint area 414 name Harwelden Mansion exact.
Anchor = footprint ring vertex-mean (-95.98791636, 36.13200845), never the NRHP point [-95.98785939999999, 36.131896297000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.1,14.17] v[-7.39,9.79] m on footprint axes
   (u at 89.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11 m / total 15 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002271 Harwelden
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Harwelden 1923, four-story English/French eclectic mansion, dark brick with light stone trim, steep slate gables, prominent polygonal bay tower with tall grouped windows + balustrade + pyramidal/gable cap at front corner, arched entrance, mullioned casements; photos front ESE + back from W. Model: 1. Massing: footprint-rooted rect u[-15.1,14.17] v[-7.39,9.79] m on footprint axes (u at 89.9°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 107.3, dist 0.0 m, area 413.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 107.3 point-in-footprint area 414 name Harwelden Mansion exact. Anchor = footprint ring vertex-mean (-95.98791636, 36.13200845), never the NRHP point [-95.98785939999999, 36.131896297000026]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Harwelden 1923, four-story English/French eclectic mansion, dark brick with light stone trim, steep slate gables, prominent polygonal bay tower with tall grouped windows + balustrade + pyramidal/gable cap at front corner, arched entrance, mullioned casements; photos front ESE + back from Stage-5 fix components: tower, arches, pilaster, transom_sill (evidence-supported: tower, arches; unsupported/generic: pilaster, transom_sill); triangles 590->714, bbox [17.5, 15.5, 28.0]->[18.1, 15.5, 28.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
