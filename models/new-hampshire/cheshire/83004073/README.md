---
nrhp_ref: 83004073
name: Richardson, Luke, House
state: new-hampshire
county: cheshire
city: Dublin
address: Hancock Rd.
gers_id: b115e5fe-4714-4988-821a-360fa1e620c2
overture_version: 4
status: finished
held_reason: null
lon: -72.0119919
lat: 42.9097317
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004073
sculpt: sculpt.py
anchor:
  lon: -72.0119919
  lat: 42.9097317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000047ea984ec60052c0d3872ea86f744540257c4a29c30052c0b55a16026f7445403d4bebcac20052c09cf232d472744540d1634adac30052c09016670c73744540e37217bcc30052c095b9f9467474454084ac5dc9c40052c0f41d577e74744540b9a81611c50052c0d8101c9771744540a7c4bf19c60052c0a2b5a2cd7174454047ea984ec60052c0d3872ea86f744540
  bbox:
  - -72.0121037
  - 42.9096377
  - -72.0118892
  - 42.9098051
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004073 — Richardson, Luke, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

1820 Greek Revival vernacular 2-story frame farmhouse, long narrow plan, gable end faces Hancock Rd, 6/6 windows, corner pilasters, small 1-story ell, later 1-story covered porch with railing along north and west sides, 1974 glass sunporch SW; separate 1912 barn/studio north not modelled. Photo: view from road facing south, gable front with 2 upper 6/6 + attic window, wraparound porch, chimney on rear slope.

## Match decision

ASSUMPTIVE identity_held: nearest b115e5fe 195.8m2 dist11.0m score29.0, next candidate 89m rejected by distance; footprint size/porch-ell outline converges with house+porch+ell, barn separate north excluded.
Chosen GERS `b115e5fe-4714-4988-821a-360fa1e620c2` v4, score 29.0, dist 11.0 m,
area 195.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0119919, 42.9097317), never the NRHP point
(-72.01175241299995, 42.90974583000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 49.5°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 5.6 m / total 8.0 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: main near-square, sunporch solid dark box): main narrowed to long 11x6.4m plan, ell/porch decks shrunk to match, sunporch rebuilt glazed (dark glass panels, white mullions/posts, low base, flat cap), corner pilasters + entablature band added, chimney brick accent.

## Judge reviews

# Judge review — 83004073 Richardson, Luke, House
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Main block is near-square instead of long narrow plan and SW sunporch is a solid dark box; narrow main block, glaze sunporch and add corner pilasters.
footprintProblem: unsure-match
Text/photo: 2-story Greek Revival vernacular farmhouse, long narrow plan, gable end to road, 6/6 sash, corner pilasters, small ell, wraparound north/west porch, 1974 glass sunporch SW. Gable-front upper windows/attic window, porch columns/roof and ell are present. Main mass is too square, porch decks over-extend, sunporch is opaque dark mass, pilasters/railing detail weak, chimney dark accent. Nearest at 11.0m but score 29.0 assumptive; footprint includes porch/ell.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains assumptive at 11.0m and sunporch glazing is brown/opaque; verify match and lighten glass.
footprintProblem: unsure-match
Improvement vs prior 3.00: main narrowed to long 11x6.4m plan, ell/porch decks shrunk, sunporch glazed with white mullions/posts and low base, corner pilasters/entablature and brick chimney added.
No regression vs stage 3: gable-front/attic windows and porch rhythm remain regular; added detail is documented.
