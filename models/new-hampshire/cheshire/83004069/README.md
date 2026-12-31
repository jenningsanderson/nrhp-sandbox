---
nrhp_ref: 83004069
name: Pumpelly Studio
state: new-hampshire
county: cheshire
city: Dublin
address: Snow Hill Rd.
gers_id: 57daaf1b-988a-422b-98ac-368c512c93f2
overture_version: 4
status: held
lon: -72.0692478
lat: 42.8987513
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004069
sculpt: sculpt.py
anchor:
  lon: -72.0692478
  lat: 42.8987513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000069acfd9d6d0452c0786d252a0a7345409e49f6636e0452c03a71dea40e734540bbb88d06700452c0abfead090e73454080ff9c386f0452c0efd1d160097345400e89d6e56f0452c02b323a2009734540f7bcd17d6f0452c0915f3fc406734540b763eaae6c0452c0735a01cf077345409eab521f6d0452c007561f590a73454069acfd9d6d0452c0786d252a0a734540
  bbox:
  - -72.0693375
  - 42.898644
  - -72.0691335
  - 42.8988844
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen 57daaf1b v4 score0 dist46.8m
  area252.7m2; next candidates 176.9m+. 25-50m band, convergence: only building near
  point and large elongated footprint fits single-story studio plus rear flat-roof
  wing. Assumptive identity_held. Anchor = footprint ring... footprint fit 2 (JUDGE,
  mean 3.00 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen 57daaf1b v4 score0
    dist46.8m area252.7m2; next candidates 176.9m+. 25-50m band, convergence: only
    building near point and large elongated footprint fits single-story studio plus
    rear flat-roof wing. Assumptive identity_held. Anchor = footprint ring... footprint
    fit 2 (JUDGE, mean 3.00 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004069 — Pumpelly Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Single-story stucco house/studio with hipped red pantile roof, Romanesque arched windows, Romanesque capitals on entrance porch columns, classical/archaeological fragments embedded in walls; 1961-62 cinder-block wing to rear in complementary form/color with flat roof; paved terrace garden. Photo 1 viewed: long white stucco block, dark tiled hip roof, paired arched windows, flat-roof wing right, stone terrace wall.

## Match decision

Chosen 57daaf1b v4 score0 dist46.8m area252.7m2; next candidates 176.9m+. 25-50m band, convergence: only building near point and large elongated footprint fits single-story studio plus rear flat-roof wing. Assumptive identity_held.
Anchor = footprint ring vertex-mean (-72.0692478, 42.8987513), never the NRHP point [-72.06982946699998, 42.899092015000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 3.6m/total 6.0m studio hip (wing flat 3.45m) from single-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: rear wing red-hipped, masses oversized/square): studio elongated 9x12m with hipped pantile roof and regular arched bays; rear wing shrunk/lowered with flat pale roof slab + parapet band, subordinate. Identity still assumptive.

## Judge reviews

# Judge review — 83004069 Pumpelly Studio
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 1961-62 rear wing given a red hipped roof instead of flat roof and both masses are oversized/square; make wing flat-roofed and subordinate, elongate studio.
footprintProblem: complex
Text/photo: single-story stucco studio, hipped red pantile roof, Romanesque arched windows, porch capitals, embedded fragments, flat-roof cinder-block rear wing set unobtrusively behind. Arches, stucco/red palette, porch columns and terrace wall are present. Render shows two large square red-hipped masses; rear wing flat roof is absent and studio elongation lost. Score 0 at 46.8m, 252.7m2: only-building convergence is not enough for footprint pass.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Rear wing is now flat-roofed but its 9.5x9.0m pale slab is oversized/square and not unobtrusive; identity at 46.8m/score 0 remains weak.
footprintProblem: complex
Improvement vs prior 2.60: studio elongated with hipped red pantile roof and regular Romanesque arches; rear wing flat slab/parapet replaces the wrong red hip.
No window-regularity regression, but wing plan/slab dominance is a silhouette defect against the photo.
