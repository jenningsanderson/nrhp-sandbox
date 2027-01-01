---
nrhp_ref: '79002028'
name: Convention Hall
state: oklahoma
county: tulsa
city: Tulsa
address: 105 W. Brady St.
gers_id: 695ca638-c5d5-4a6a-946e-156295b8a401
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99538694
lat: 36.15811741
eave_height_m: 15
total_height_m: 19
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002028
sculpt: sculpt.py
anchor:
  lon: -95.99538694
  lat: 36.15811741
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000066e9f989b9ff57c00e12a27c41144240af48a709b6ff57c045b2913534144240fc89ca86b5ff57c00f852a9034144240c15a1025b5ff57c0aa7d3a1e33144240f4aed579afff57c0f04ba203371442404d3c56dfafff57c0608b828538144240e848d345afff57c0a1d634ef38144240aa0a0dc4b2ff57c09bbae12d46144240868a1645b4ff57c077fea325451442408c193ca7b4ff57c09a44189a4614424078b6476fb8ff57c090d0e000441442407e48090bb8ff57c09c0e09844214424066e9f989b9ff57c00e12a27c41144240
  bbox:
  - -95.9956994
  - 36.15781
  - -95.9950728
  - 36.1584046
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

# 79002028 — Convention Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Convention Hall / Tulsa Theater 1913, four-story red brick hall/theater, large gabled auditorium volume, blond brick two-story lobby addition at front (photo SE), bricked/painted street elevations, arched openings, stage house; photos SE + west.

## Match decision

Chosen GERS `695ca638-c5d5-4a6a-946e-156295b8a401` v2, score 90.0, dist 0.0 m,
area 2270.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 2270 name Tulsa Theater = same building reuse.
Anchor = footprint ring vertex-mean (-95.99538694, 36.15811741), never the NRHP point [-95.99542186299999, 36.15808526400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-29.8,29.84] v[-20.1,20.29] m on footprint axes
   (u at -66.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 15 m / total 19 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002028 Convention Hall
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Convention Hall / Tulsa Theater 1913, four-story red brick hall/theater, large gabled auditorium volume, blond brick two-story lobby addition at front (photo SE), bricked/painted street elevations, arched openings, stage house; photos SE + west. Model: 1. Massing: footprint-rooted rect u[-29.8,29.84] v[-20.1,20.29] m on footprint axes (u at -66.8°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2270.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 2270 name Tulsa Theater = same building reuse. Anchor = footprint ring vertex-mean (-95.99538694, 36.15811741), never the NRHP point [-95.99542186299999, 36.15808526400008]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Convention Hall / Tulsa Theater 1913, four-story red brick hall/theater, large gabled auditorium volume, blond brick two-story lobby addition at front (photo SE), bricked/painted street elevations, arched openings, stage house; photos SE + Stage-5 fix components: arches, pilaster, transom_sill, parapet (evidence-supported: arches; unsupported/generic: pilaster, transom_sill, parapet); triangles 834->922, bbox [59.1, 19, 69.5]->[59.1, 19, 71.2] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
