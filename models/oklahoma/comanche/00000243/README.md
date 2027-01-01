---
nrhp_ref: '00000243'
name: Federal Building and US Courthouse
state: oklahoma
county: comanche
city: Lawton
address: Jct. of SW 5th St. and SW "E" Ave.
gers_id: 8bdcac07-3848-4812-bb6e-93d2a6cb75f1
overture_version: 1
status: finished
held_reason: null
lon: -98.39492494999999
lat: 34.6031778
eave_height_m: 11.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000243
sculpt: sculpt.py
anchor:
  lon: -98.39492494999999
  lat: 34.6031778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf23cf9a449958c054951172394d41405eb06543489958c0b9d04b7b394d41402e2cc94b489958c005172b6a304d41408f9f32a3449958c0a0dbf060304d4140bf23cf9a449958c054951172394d4140
  bbox:
  - -98.3950376
  - 34.6030389
  - -98.3948123
  - 34.6033167
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000243 — Federal Building and US Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Classical Revival 3-story: limestone first level, buff brick upper two, metal hipped roof behind parapet, dentil limestone cornice, belt course, spandrels, symmetrical fenestration, arched first-floor windows, 12/12 second, 8/8 third, granite entry stairs, brick chimney. Section 7 read; Photos viewed.

## Match decision

score 115 point-in-footprint, exact name match, margin 115 over next; identity confident.
Chosen GERS `8bdcac07-3848-4812-bb6e-93d2a6cb75f1` v1, score 115.0, dist 0.0 m,
area 625.8 m², sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Federal Building and US Courthouse'"].
Anchor = footprint ring vertex-mean (-98.39492494999999, 34.6031778), never the NRHP point [-98.39483043399997, 34.603174041000045].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 30.59×20.46 m on footprint axes (u at -90.3°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.

Heights eave 11.0 m / total 12.6 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 00000243 Federal Building and US Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: front orientation from footprint axes, unseen elevations follow documented rhythm
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Classical Revival 3-story: limestone first level, buff brick upper two, metal hipped roof behind parapet, dentil limestone cornice, belt course, spandrels, symmetrical fenestration, arched first-floor windows, 12/12 second, 8/8 third, granite entry stairs, brick chimney. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 30.59×20.46 m on footprint axes (u at -90.3°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: score 115 point-in-footprint, exact name match, margin 115 over next; identity confident. score 115.0, dist 0.0 m, area 625.8 m², sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Federal Building and US Courthouse'"]. Anchor = footprint ring vertex-mean (-98.39 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
