---
nrhp_ref: 79000318
name: Pierce, Franklin, House
state: new-hampshire
county: merrimack
city: Concord
address: 52 S. Main St.
gers_id: 0f42dc9e-ece9-485e-a3ee-39a2f87bddb5
overture_version: 2
status: finished
lon: -71.533744
lat: 43.200340499999996
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000318
sculpt: sculpt.py
anchor:
  lon: -71.533744
  lat: 43.200340499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ee00ed429e251c0bf28417fa199454081cd397826e251c00b5ef415a4994540695721e527e251c0b6679604a8994540556af6402be251c06a32e36da59945406ee00ed429e251c0bf28417fa1994540
  bbox:
  - -71.53389
  - 43.200241
  - -71.533598
  - 43.20044
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000318 — Pierce, Franklin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1852 square masonry house modernised French Second Empire: stucco over brick, patterned slate mansard, dentilled cornice, triple-bracket eaves, pedimented/pilastered dormers, round-headed central double door, square-column flat-roof entrance porch with paired brackets, paired round-headed windows above entry, narrow paired 4/4 windows elsewhere, south bay window, rear (west) ell; east front to Main St. Photo 1 (front) viewed.

## Match decision

confident: score 40.0, dist 0.0m, area 280m2; next 378m2 at 10m rejected as neighbouring Second Empire block. Footprint 18.8x15.2m = main block + rear ell merged rectangle; main modelled at front (+u, ENE) with porch inset to footprint edge, ell behind. Chosen GERS `0f42dc9e-ece9-485e-a3ee-39a2f87bddb5` v2, score 40.0,
dist 0.0 m, area 280 m². Anchor = footprint ring
vertex-mean (-71.533744, 43.200340499999996), never the NRHP point [-71.53363693099993, 43.20037371800004].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 7.2m/total 10.4m: two tall storeys + mansard storey from Photo 1 proportion; Overture height 4.82m is ML underestimate, not used. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 79000318 Pierce, Franklin, House
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/3/4/4/3 = 3.60
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Window and cap the blank south bay, add ell windows, and flatten/steepen mansard profile toward patterned-slate Second Empire form.
footprintProblem: merged
Square stucco main block, steep mansard-like hip with pedimented dormers (3 front), paired narrow windows, paired round-headed windows over round-headed double door, square-column flat-roof porch with brackets: strong match to text/photo.
South bay projection is a blank uncapped box with no bay windows; rear ell has only a rear door.
Dentilled cornice band, triple-bracket eaves and raised base present; chimney plausible.
Confident point match; 280 m2 outline is main+ell merged rectangle, modelled within it with porch to edge.
