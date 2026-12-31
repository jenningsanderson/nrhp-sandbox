---
nrhp_ref: 83004072
name: Richardson, John, Homestead
state: new-hampshire
county: cheshire
city: Dublin
address: Hancock Rd.
gers_id: d276b84a-0490-4b9f-b21e-fbd351e9fff8
overture_version: 4
status: held
lon: -72.0010924
lat: 42.9171324
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004072
sculpt: sculpt.py
anchor:
  lon: -72.0010924
  lat: 42.9171324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000014e5773f130052c0a314be0864754540ebf5381d120052c0cdc17d2e64754540a3eab2f3110052c0a4d8767f617545403f9ea74b100052c0043dd4b66175454033c2db83100052c0f0abcd5a65754540448655bc110052c07300b33165754540aff490df110052c0955a947e67754540f6cbcc71130052c08af4914a6775454014e5773f130052c0a314be0864754540
  bbox:
  - -72.0011868
  - 42.9170379
  - -72.0009946
  - 42.9172209
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen d276b84a v4 score16.6 dist23.4m
  area179.2m2; nearest defensible <=25m, stepped footprint fits house plus north addition/garage
  range. Assumptive identity_held. Anchor = footprint ring vertex-mean (-72.0010924,
  42.9171324), never the NRHP point... footprint fit 3 (JUDGE, mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen d276b84a v4 score16.6
    dist23.4m area179.2m2; nearest defensible <=25m, stepped footprint fits house
    plus north addition/garage range. Assumptive identity_held. Anchor = footprint
    ring vertex-mean (-72.0010924, 42.9171324), never the NRHP point... footprint
    fit 3 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004072 — Richardson, John, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Substantial 2.5-story 5-bay frame clapboarded farmhouse (1798), 6/6 windows, central doorway with sidelights, corner pilasters joining entablature-like cornice across front, 2 inside original brick chimneys, pairs of 9/6 windows in gables; recent small brick 1-story addition on north set back; also north 1.5-story 3-door garage and gambrel-roofed barn. Photo 1 viewed: white gable-front house, dark shutters, 3-bay gable front, long 5-bay side, two brick chimneys.

## Match decision

Chosen d276b84a v4 score16.6 dist23.4m area179.2m2; nearest defensible <=25m, stepped footprint fits house plus north addition/garage range. Assumptive identity_held.
Anchor = footprint ring vertex-mean (-72.0010924, 42.9171324), never the NRHP point [-72.00124060199994, 42.91685430800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 6.0m/total 9.0m main (north range 3.2/5.4m) from 2.5-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: north range conflates brick addition/garage, gambrel barn missing, chimneys dark green-black): north split into low brick addition (accent), lowered 3-door garage, and gambrel barn (two-tier roof) as separate masses; accent now brick-brown so chimneys read brick; shutters both front floors.

## Judge reviews

# Judge review — 83004072 Richardson, John, Homestead
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: North range conflates brick addition and 3-door garage and omits gambrel barn; separate/lower north volumes and make chimneys brick, not dark green-black.
footprintProblem: complex
Text/photo: substantial 2.5-story 5-bay farmhouse, 6/6 sash, sidelighted central door, corner pilasters/entablature cornice, 2 brick chimneys, paired gable 9/6 windows, north brick addition, 3-door garage and gambrel barn. Main block gable front, 5-bay side, pilasters and paired gable windows are convincing. North volumes are conflated into one gabled range, gambrel barn missing, chimneys dark accent not brick, shutters absent. Assumptive 23.4m stepped match.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Main block is near-square (10.5m gable front x 11m deep) versus narrow gable-front/long 5-bay side in photo; north complex identity remains assumptive.
footprintProblem: complex
Improvement vs prior 3.20: north brick addition, lowered 3-door garage and gambrel barn are separate masses, chimneys brick-brown, shutters added both front floors.
Slight regression risk: gambrel reads as stacked gables and shutters share brown brick accent; window rhythm itself stays regular.
