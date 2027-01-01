---
nrhp_ref: 09000076
name: Washington Elementary School
state: oklahoma
county: kay
city: Blackwell
address: 723 W. College
gers_id: cd6e9461-da68-426c-8116-4b11bd2134b9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.29272875
lat: 36.80090469
eave_height_m: 4.0
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000076
sculpt: sculpt.py
anchor:
  lon: -97.29272875
  lat: 36.80090469
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000bc163e6cb35258c00759bb92896642407b55c26eb35258c053a2db018d664240c80c54c6bf5258c0352d0cec8c664240c80c54c6bf5258c0e719fb928d66424019b4eb39c45258c06a9cf28d8d664240ef343e38c45258c0e3c4573b8a66424007edd5c7c35258c078842e3c8a6642403d8d6ac7c35258c0e46e6b66886642402dbe5763bf5258c0a2adef68886642400f60915fbf5258c0b1f4465277664240aa0a0dc4b25258c058f1fc58776642400a2a4fc5b25258c0e5b3e1557b664240d5f48f74bc5258c03eb72b4f7b6642400b952474bc5258c0aab5d5517a664240045f8720bd5258c015f6fe507a6642408dfd7623bd5258c0cbd534947f664240467fc39fbc5258c05f950b957f664240db3e9aa0bc5258c00b3554d680664240d4861e8cb35258c0002b76ea8066424092c5a28eb35258c004f6e2d58366424099637957bd5258c051c13cbf836642408121ab5bbd5258c0f0d46d9a8866424046239f57bc5258c0ae13f29c88664240dbe27558bc5258c06661f48189664240bc163e6cb35258c00759bb9289664240
  bbox:
  - -97.2932267
  - 36.8005164
  - -97.292161
  - 36.8011955
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000076 — Washington Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read. 1949+1956 Modern finger-plan 1-story brick elementary, 3 identical rectangular shed-roof sections, flat metal open-air corridor on round poles, auditorium west/north with glass entry, ribbon windows.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `cd6e9461-da68-426c-8116-4b11bd2134b9` v1, score 90.0, dist 0.0 m,
area 3206.5 m², sources ['OpenStreetMap']. score 90 point-in area 3206 merged/complex footprint incl wings+auditorium+corridor; historic finger massing modelled inside rect, not solid block. identity complex/merged flag.
Anchor = footprint ring vertex-mean (-97.29272875, 36.80090469), never the NRHP point [-97.29262139699995, 36.80081013000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-44.34,50.55] v[-42.9,32.17] m on footprint axes
   (u at 0.1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.0 m / total 5.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat wing slabs with floating windows; school massing/openings weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000076 Washington Elementary School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: render: flat wing slabs with floating windows; school massing/openings weak
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read. 1949+1956 Modern finger-plan 1-story brick elementary, 3 identical rectangular shed-roof sections, flat metal open-air corridor on round poles, auditorium west/north with glass entry, ribbon windows. Model: 1. Massing: footprint-rooted rect u[-44.34,50.55] v[-42.9,32.17] m on footprint axes (u at 0.1°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 3206.5 m², sources ['OpenStreetMap']. score 90 point-in area 3206 merged/complex footprint incl wings+auditorium+corridor; historic finger massing modelled inside rect, not solid block. identity complex/merged flag. Anchor = footprint ring vertex-mean (-97.29272875, 36.8 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: render: flat wing slabs with floating windows; school massing/openings weak
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read. 1949+1956 Modern finger-plan 1-story brick elementary, 3 identical rectangular shed-roof sections, flat metal open-air corridor on round poles, auditorium west/north with glass entry, ribbon windows. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429). Stage-5 fix components: ribbon, arches, pilaster, transom_sill (evidence-supported: ribbon, arches; unsupported/generic: pilaster, transom_sill); triangles 1048->1152, bbox [95.3, 5.5, 79.3]->[95.3, 5.5, 79.3] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
