---
nrhp_ref: '15000664'
name: Bartlett Roundhouse
state: new-hampshire
county: carroll
city: Bartlett
address: S. of US 302 between Pine St. & Albany Ave.
gers_id: 1ef36af5-7ba6-4042-8319-fbafcebe9f47
overture_version: 2
status: finished
held_reason: null
lon: -71.28739775
lat: 44.076698125
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000664
sculpt: sculpt.py
anchor:
  lon: -71.28739775
  lat: 44.076698125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008ddbc3b961d251c0a506e45cd409464018f1f85168d251c05dde1caed50946405ffc7e7b68d251c0ddb5847cd00946409c65bbe765d251c08f183db7d00946400833b78c65d251c07233dc80cf094640ba8102ef64d251c0af3d586bcd0946404b79083e61d251c02b9b83b1cf094640a40689a361d251c0be688f17d20946408ddbc3b961d251c0a506e45cd4094640
  bbox:
  - -71.2876271
  - 44.0765814
  - -71.2871852
  - 44.0768335
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000664 — Bartlett Roundhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+embedded photos (Photos PDF not digitized))

1887 single-story wood-frame roundhouse, polygonal segment-of-circle plan (4 surviving stalls, 2 southern removed c1950), mono-pitch built-up asphalt roof sloping down to north, slight eave overhang exposed rafters, deteriorated green clapboard, concrete frostwall. East facade 4 sets vertical-board double doors with 4x2-light panels; south c1950 wall multi-light upper windows + lower windows/doorway (gray clapboard section); north wall 7 boarded windows (4 original 8/8 east, 3 larger 12/12 west 1913); west rear 4 windows. Embedded Photos 1-3 viewed: green walls, dark mono-pitch roof, open stall doors east.

## Match decision

confident: 1ef36af5-7ba6-4042-8319-fbafcebe9f47 v2 score 115.0 dist 0.0m area 645.2m2 name=Bartlett Roundhouse evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Bartlett Roundhouse'"]. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.28739775, 44.076698125), never the NRHP point [-71.28731899999997, 44.07668300000006].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.40, largest discrepancy: pyramidal fan roof vs mono-pitch): roof is now one mono-pitch plane (6.0m south edge sloping to 4.1m north, ~0.35m eave overhang), walls rise to meet the plane on every edge (no floating south edge), undocumented vent stacks and floating east fascia removed, frostwall follows the polygonal plan. Stall doors/north 8/8+12/12 rhythm unchanged.

Heights eave 4.2 m / total 6.0 m. Eave 4.2m/total 6.0m mono-pitch (north edge 4.4m) from 1-story stall form + photos.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 15000664 Bartlett Roundhouse
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 2/4/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Replace fan-triangulated roof with one mono-pitch plane sloping down to north
footprintProblem: none
Polygonal stall-segment plan, 4 east double doors, north 8/8+12/12 windows and green clapboard match embedded photos.
Roof is a pyramidal fan, not the documented single mono-pitch built-up roof — largest silhouette error.
South multi-light wall present; inferred roof vent stacks are undocumented additions.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: East stall-door glazing and south multi-light wall still simplified
footprintProblem: none
Roof is now one mono-pitch plane sloping to the north with walls meeting it and undocumented vent stacks removed — the stage-3 pyramidal fan silhouette error is gone.
Polygonal stall plan, 4 east double doors and north 8/8+12/12 rhythm unchanged. Improvement +0.40 over prior 3.40.
