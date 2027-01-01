---
nrhp_ref: '94000480'
name: Cushing Armory
state: oklahoma
county: payne
city: Cushing
address: 218 S. Little Ave.
gers_id: d2d36149-8bf3-4723-889d-bfb7ac42a5ae
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.76723591
lat: 35.97821984
eave_height_m: 7.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000480
sculpt: sculpt.py
anchor:
  lon: -96.76723591
  lat: 35.97821984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f83f76cd1a3158c0acd4a2f43bfd4140c39fe1cd1a3158c02453f4763afd4140fd21ecca1d3158c0e29178793afd4140502047ce1d3158c0cf87670932fd4140169e3cd11a3158c01049e30632fd4140e0fda7d11a3158c0e126a3ca30fd4140ef303729163158c064a99ac530fd41403c139a24163158c0c41671f03bfd4140f83f76cd1a3158c0acd4a2f43bfd4140
  bbox:
  - -96.7674442
  - 35.9780509
  - -96.7669765
  - 35.9783922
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

# 94000480 — Cushing Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

Cushing Armory WPA uncoursed white ashlar sandstone, cut-stone parapet/coping castellated facade, T-plan narrower flat-roof administrative section at right angles centered on west elevation of drill hall, west entrance pedimented pilasters/embasures, groups of four steel hopper windows each side, corner pedimented pilasters above roofline, crenelation incisions. Text read, photo viewed.

## Match decision

Chosen GERS `d2d36149-8bf3-4723-889d-bfb7ac42a5ae` v4, score 90.0, dist 0.0 m,
area 1432.5 m², sources ['Microsoft ML Buildings']. point-in score90 area1432.5 42x38m T-plan footprint.
Anchor = footprint ring vertex-mean (-96.76723591, 35.97821984), never the NRHP point
(-96.76698130899996, 35.97829758200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.4×38.8 m block on footprint axes
   (u at 177.3°, front at +v bearing 270°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.8 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 94000480 Cushing Armory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Cushing Armory WPA uncoursed white ashlar sandstone, cut-stone parapet/coping castellated facade, T-plan narrower flat-roof administrative section at right angles centered on west elevation of drill hall, west entrance pedimented pilasters/embasures, groups of four steel hopper windows each side, corner pedimented pilasters above roofline, crenelation incisions. Text read, photo viewed. Model: 1. Massing: footprint-rooted 43.4×38.8 m block on footprint axes (u at 177.3°, front at +v bearing 270°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 90.0, dist 0.0 m, area 1432.5 m², sources ['Microsoft ML Buildings']. point-in score90 area1432.5 42x38m T-plan footprint. Anchor = footprint ring vertex-mean (-96.76723591, 35.97821984), never the NRHP point (-96.76698130899996, 35.97829758200004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Cushing Armory WPA uncoursed white ashlar sandstone, cut-stone parapet/coping castellated facade, T-plan narrower flat-roof administrative section at right angles centered on west elevation of drill hall, west entrance pedimented pilasters/embasures, groups of four steel hopper windows each side, corner pedimented Stage-5 fix components: parapet, pilaster, transom_sill (evidence-supported: parapet, pilaster; unsupported/generic: transom_sill); triangles 786->800, bbox [46.2, 9.3, 41.4]->[46.2, 9.3, 41.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
