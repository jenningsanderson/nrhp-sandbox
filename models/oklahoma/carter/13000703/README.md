---
nrhp_ref: '13000703'
name: Turner House
state: oklahoma
county: carter
city: Ardmore
address: 1501 3rd Ave., SW.
gers_id: 0c2c9781-20fe-4ac5-b192-bc88e087c395
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Score 19.9 dist
  20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as
  oversize neighbour. Identity_held assumptive nearest<=25m.'
lon: -97.14737142
lat: 34.17167804
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000703
sculpt: sculpt.py
anchor:
  lon: -97.14737142
  lat: 34.17167804
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005d46fb696d4958c0f2c693eef815414081da5ec16c4958c04bcadde7f8154140930035b56c4958c0206dd223fc15414085741d4f704958c0491a9249fc154140c130aa56704958c0a499dd49fa1541408044b86e6f4958c03e5ea340fa154140c7212c746f4958c01b182fccf8154140aadd0abc6e4958c0e05ba2c4f81541405cfba7c06e4958c0ab347392f7154140a4236f6f6d4958c0c97b3084f71541405d46fb696d4958c0f2c693eef8154140
  bbox:
  - -97.1474816
  - 34.1716161
  - -97.14726
  - 34.1717617
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Score 19.9
    dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected
    as oversize neighbour. Identity_held assumptive nearest<=25m.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000703 — Turner House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1935 one-story Spanish/Mediterranean Revival house, 1558 sq ft, buff coursed brick, hipped terracotta pantile roof with cross gables, covered arched entry with hipped roof, tripartite arched window, two brick chimneys with mission caps, brick knee-wall patio. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `0c2c9781-20fe-4ac5-b192-bc88e087c395` v4, score 19.9, dist 20.1 m,
area 238.1 m², sources Microsoft ML Buildings. Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive nearest<=25m.
Anchor = footprint ring vertex-mean (-97.14737142, 34.17167804), never the NRHP point
(-97.14757278899998, 34.171925987000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.3×15.7 m frame on footprint axes (u at -1.4°),
   roof/tower massing per nomination (hip).
2. Openings/features: 3-bay front / 3-bay sides, 1 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; service/garage bay door with header on front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.4 m / total 5.6 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 13000703 Turner House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/3/3.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive nearest<=25m.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1935 one-story Spanish/Mediterranean Revival house, 1558 sq ft, buff coursed brick, hipped terracotta pantile roof with cross gables, covered arched entry with hipped roof, tripartite arched window, two brick chimneys with mission caps, brick knee-wall patio. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted 20.3×15.7 m frame on footprint axes (u at -1.4°), roof/tower massing per nomination (hip). 2. Openings/features: 3-bay front / 3-bay sides, 1 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 19.9, dist 20.1 m, area 238.1 m², sources Microsoft ML Buildings. Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive nearest<=25m. Anchor = footprint ring vertex-mean (-97.14737142, 34.17167804), never th Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 2.5/3.5/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive nearest<=25m.
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; service/garage bay door with header on front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
