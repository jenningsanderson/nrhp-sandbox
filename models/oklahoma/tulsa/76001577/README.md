---
nrhp_ref: '76001577'
name: McBirney, James H., House
state: oklahoma
county: tulsa
city: Tulsa
address: 1414 S. Galveston
gers_id: 6e7b2f5f-6dee-4350-8c7b-6f8a2271c110
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 25.8m score 14.2 area 482 - assumptive
  identity_held (road/address convergence, no other house-scale candidate); garage-scale
  78m2 candidate rejected. Awaiting independent judge.'
lon: -95.99768017
lat: 36.14193391
eave_height_m: 10
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001577
sculpt: sculpt.py
anchor:
  lon: -95.99768017
  lat: 36.14193391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000965753fedaff57c048403b962d124240bf0177eadbff57c030fe6c9a2d124240a7bfa8eedbff57c09c5e73582b124240ae235866dbff57c0de1fef552b1242406c62dc68dbff57c03e5c72dc29124240609d19b3dbff57c068db1fde29124240e93b09b6dbff57c0d4f36e2c28124240e96cb713dbff57c080f5132928124240dd4bd015dbff57c051d3d3ec26124240bb1f01edd8ff57c057d8c2e226124240c740e8ead8ff57c06985330928124240d4e06c29d6ff57c0b04b9efc27124240ec223b25d6ff57c04419aa622a1242402cdbe275d8ff57c06793686e2a124240d9dc8772d8ff57c08a63134f2c1242400259993ad9ff57c0722145532c124240431a1538d9ff57c0007ad0a22d124240432e8210daff57c0e93702a72d12424019afd40edaff57c0e87981a32e1242406cd8a5fcdaff57c065f789a82e124240965753fedaff57c048403b962d124240
  bbox:
  - -95.9977986
  - 36.1418117
  - -95.9974454
  - 36.1420489
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 25.8m score 14.2 area 482 -
    assumptive identity_held (road/address convergence, no other house-scale candidate);
    garage-scale 78m2 candidate rejected. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001577 — McBirney, James H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

McBirney Mansion 1927-28, three/four-level Tudor Gothic brick/stone/stucco, steep gables, arched front entrance, grouped casements, stone trim, photo front from SE with circular drive; irregular picturesque massing.

## Match decision

Chosen GERS `6e7b2f5f-6dee-4350-8c7b-6f8a2271c110` v2, score 14.2, dist 25.8 m,
area 482.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected.
Anchor = footprint ring vertex-mean (-95.99768017, 36.14193391), never the NRHP point [-95.99802096599996, 36.14171738600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.66,21.12] v[-13.44,12.65] m on footprint axes
   (u at -0.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 10 m / total 13 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001577 McBirney, James H., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: McBirney Mansion 1927-28, three/four-level Tudor Gothic brick/stone/stucco, steep gables, arched front entrance, grouped casements, stone trim, photo front from SE with circular drive; irregular picturesque massing. Model: 1. Massing: footprint-rooted rect u[-10.66,21.12] v[-13.44,12.65] m on footprint axes (u at -0.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 14.2, dist 25.8 m, area 482.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected. Anchor = footprint ring vertex-mean (-95.9976801 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: McBirney Mansion 1927-28, three/four-level Tudor Gothic brick/stone/stucco, steep gables, arched front entrance, grouped casements, stone trim, photo front from SE with circular drive; irregular picturesque Stage-5 fix components: arch (evidence-supported: arch; unsupported/generic: none); triangles 504->542, bbox [32.4, 13.6, 27.4]->[32.4, 13.6, 27.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
