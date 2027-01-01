---
nrhp_ref: '16000371'
name: Edmond Ice Company
state: oklahoma
county: oklahoma
city: Edmond
address: 101-109 W. 2nd St.
gers_id: 949de9bc-013c-4e60-ad4f-f4283e0c792e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 31.3 nearest 8.7m, complex/partial footprint
  429m2; stable/metal building not modelled. Awaiting judge.'
lon: -97.48419549
lat: 35.65365414
eave_height_m: 7.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000371
sculpt: sculpt.py
anchor:
  lon: -97.48419549
  lat: 35.65365414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000d6fd6e0fd5e58c0559ba49eaad341405a965412fe5e58c0da9fd513a7d34140af720dd8fa5e58c04c5bb79ca6d341404ac4a574fa5e58c012ceb8baadd34140851b3a87fc5e58c0fae70e07aed341408b4e3ba1fc5e58c001971128acd341408f615ffcfe5e58c0e3ab787eacd34140d755dc13ff5e58c026451acbaad341400d6fd6e0fd5e58c0559ba49eaad34140
  bbox:
  - -97.4843187
  - 35.6535221
  - -97.4840366
  - 35.6537484
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 31.3 nearest 8.7m, complex/partial
    footprint 429m2; stable/metal building not modelled. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000371 — Edmond Ice Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Edmond Ice Co complex from 1909: east asymmetrical single-story brick/stone creamery+ice house (4000sqft) attached to two-story brick bottling works, west rock-face concrete-block stable, modern metal building far west. Photos in nomination text viewed (interior/stable).

Cache: `cache-ok7-5/16000371-Text.pdf` + `16000371-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 949de9bc-013c-4e60-ad4f-f4283e0c792e v4, score 31.3, dist 8.7m, area 429m2, sources ['Microsoft ML Buildings'], evidence ['dist 8.7m'], margin 11.3 over next candidate. identity_held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.48419549, 35.65365414), never the NRHP point
(-97.48435899999998, 35.65377100000006). Model frame u at 84.9°, model 24.1×24.5 m
centred (-1.4, -1.2) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 7.5 m / total 8.2 m from nomination
stories/dimensions and photo proportion. Wall [0.58, 0.36, 0.28, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): service/garage bay door with header on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000371 Edmond Ice Company
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Edmond Ice Co complex from 1909: east asymmetrical single-story brick/stone creamery+ice house (4000sqft) attached to two-story brick bottling works, west rock-face concrete-block stable, modern metal building far west. Photos in nomination text viewed (interior/stable). Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 949de9bc-013c-4e60-ad4f-f4283e0c792e v4, score 31.3, dist 8.7m, area 429m2, sources ['Microsoft ML Buildings'], evidence ['dist 8.7m'], margin 11.3 over next candidate. identity_held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled. Awaiting j Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 31.3 nearest 8.7m, complex/partial footprint 429m2; stable/metal building not modelled.
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Edmond Ice Co complex from 1909: east asymmetrical single-story brick/stone creamery+ice house (4000sqft) attached to two-story brick bottling works, west rock-face concrete-block stable, modern metal building far west. Photos in nomination text viewed (interior/stable). Cache: `cache-ok7-5/16000371-Text.pdf` + Stage-5 fix components: service, reveals (evidence-supported: service, reveals; unsupported/generic: none); triangles 680->720, bbox [26.7, 11.5, 26.3]->[26.7, 11.5, 26.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
