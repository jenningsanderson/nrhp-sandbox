---
nrhp_ref: '99000352'
name: Page Memorial Library
state: oklahoma
county: tulsa
city: Sand Spring
address: 6 E. Broadway
gers_id: 60b1886c-07a9-4794-ab35-87864588acff
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.10990579
lat: 36.13992131
eave_height_m: 9
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000352
sculpt: sculpt.py
anchor:
  lon: -96.10990579
  lat: 36.13992131
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000bb54b659060758c0c5991540e711424044f3a55c060758c07033260eea114240eb347799060758c01dbf0177ea114240cc4642b6070758c0cac0a673ea114240c1255bb8070758c00aaafc21ec114240ba8d61a9090758c0f86c1d1cec114240900eb4a7090758c088ff2a76ea1142409b9f2cc60a0758c0cac0a673ea114240d19be50d0b0758c0418177f2e91142407d9d8a0a0b0758c090e2772ee7114240fba765b50a0758c03122f6aee61142409b8823b40a0758c090e8afa1e5114240e54691b5060758c01fa397ace51142405ca8a1b2060758c03122f6aee6114240bb54b659060758c0c5991540e7114240
  bbox:
  - -96.1100497
  - 36.1398203
  - -96.1097626
  - 36.1400187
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

# 99000352 — Page Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Page Memorial Library, Sand Springs: two/three-story light stucco/brick Classical/Art Deco library, symmetrical front with three tall grouped windows, central entrance up steps, flat roof/parapet with inscription band (lettering not modelled), side windows; photo front.

## Match decision

Chosen GERS `60b1886c-07a9-4794-ab35-87864588acff` v2, score 90.0, dist 0.0 m,
area 458.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 458 name Sand Springs Cultural & Historical Museum = reuse.
Anchor = footprint ring vertex-mean (-96.10990579, 36.13992131), never the NRHP point [-96.11003788899995, 36.139941419000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.92,12.83] v[-11.09,10.73] m on footprint axes
   (u at 0.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 9 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 99000352 Page Memorial Library
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Page Memorial Library, Sand Springs: two/three-story light stucco/brick Classical/Art Deco library, symmetrical front with three tall grouped windows, central entrance up steps, flat roof/parapet with inscription band (lettering not modelled), side windows; photo front. Model: 1. Massing: footprint-rooted rect u[-12.92,12.83] v[-11.09,10.73] m on footprint axes (u at 0.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 458.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 458 name Sand Springs Cultural & Historical Museum = reuse. Anchor = footprint ring vertex-mean (-96.10990579, 36.13992131), never the NRHP point [-96.11003788899995, 36.13994 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Page Memorial Library, Sand Springs: two/three-story light stucco/brick Classical/Art Deco library, symmetrical front with three tall grouped windows, central entrance up steps, flat roof/parapet with inscription band (lettering not modelled), side windows; photo Stage-5 fix components: parapet, sign, pilaster, transom_sill (evidence-supported: parapet, sign; unsupported/generic: pilaster, transom_sill); triangles 440->456, bbox [25.0, 9.5, 22.8]->[26.0, 9.5, 22.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
