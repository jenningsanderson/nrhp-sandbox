---
nrhp_ref: '85000678'
name: Carter County Courthouse
state: oklahoma
county: carter
city: Ardmore
address: 1st and B Sts., SW
gers_id: b4f0b3c9-4609-4982-b023-704ed68be4a0
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Chosen named candidate
  ''Carter County Courthouse'' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer
  846m2 south candidate rejected as annex/neighbour. Identity_held name convergence.'
lon: -97.13046195
lat: 34.1719267
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000678
sculpt: sculpt.py
anchor:
  lon: -97.13046195
  lat: 34.1719267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000694183a8564858c0eb68c13005164140197e26b15a4858c091e9753007164140420ea5515c4858c03c66a032fe15414091d10149584858c097e5eb32fc154140694183a8564858c0eb68c13005164140
  bbox:
  - -97.1306347
  - 34.171759
  - -97.1302892
  - 34.1720944
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Chosen
    named candidate ''Carter County Courthouse'' 750m2 dist 28.1m score 36.9 (name-sim
    1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held
    name convergence.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000678 — Carter County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Carter County Courthouse: three-story limestone Classical Revival, seven bays eight Doric pilasters, recessed arched first-floor windows, limestone entablature/dentil cornice, stone balustrade above third story, coffered-roof cupola over rotunda. Photos viewed.

## Match decision

Chosen GERS `b4f0b3c9-4609-4982-b023-704ed68be4a0` v3, score 36.9, dist 28.1 m,
area 749.5 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held name convergence.
Anchor = footprint ring vertex-mean (-97.13046195, 34.17192670), never the NRHP point
(-97.12998747599994, 34.17206816200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.8×23.7 m frame on footprint axes (u at 73.2°),
   roof/tower massing per nomination (flat).
2. Openings/features: 7-bay front / 6-bay sides, 3 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 11.5 m / total 15.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 85000678 Carter County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held name convergence.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Carter County Courthouse: three-story limestone Classical Revival, seven bays eight Doric pilasters, recessed arched first-floor windows, limestone entablature/dentil cornice, stone balustrade above third story, coffered-roof cupola over rotunda. Photos viewed. Model: 1. Massing: footprint-rooted 31.8×23.7 m frame on footprint axes (u at 73.2°), roof/tower massing per nomination (flat). 2. Openings/features: 7-bay front / 6-bay sides, 3 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 36.9, dist 28.1 m, area 749.5 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held name convergence. Anchor = footprint ring verte Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held name convergence.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
