---
nrhp_ref: 03000908
name: Rialto Building
state: arizona
county: pima
city: Tucson
address: 300-320 E. Congress St.
gers_id: 33dc8423-299c-4704-b343-8cdf77d09439
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: NRHP point offset ~186m north of named merged
  footprint shared with 03000909'
lon: -110.96665175
lat: 32.22180898
eave_height_m: 9.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000908
sculpt: sculpt.py
anchor:
  lon: -110.96665175
  lat: 32.22180898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000084e9c59adbbd5bc0f3c6eea76b1c4040d311c0cde2bd5bc0f3e093f36a1c4040cedebeb3e2bd5bc05783e629611c404093b8d8fedfbd5bc00a8a7a1c611c404052f75c01e0bd5bc0e445cb26651c404053454ce4ddbd5bc014ca671e651c40403b037ee8ddbd5bc0108f6912611c4040a1890b9bdcbd5bc06992b30b611c4040302dea93dcbd5bc01f0d4c135b1c4040cd2ececed8bd5bc060a0b5ec5a1c404055fbcff5d8bd5bc0e1e533ea6b1c404084e9c59adbbd5bc0f3c6eea76b1c4040
  bbox:
  - -110.966968
  - 32.2215248
  - -110.9663579
  - 32.2220433
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: NRHP point offset ~186m north of named
    merged footprint shared with 03000909'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000908 — Rialto Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1919-20 Rialto Building commercial/apartment component, Spanish Colonial Revival two-part block: ten Congress St commercial bays 12-22ft with cream plastered-brick piers/tile diamonds, red finish-brick end blocks, recessed apartment zone behind trellised balcony with Mission-tile pitched roof, pale-green balcony walls/planters, paired 9/1 windows, west 5th Ave six-bay facade, flat composition roof. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `33dc8423-299c-4704-b343-8cdf77d09439` v3, score 25.0, dist 186.3 m,
area 2251.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Rialto Building'.
identity reassigned by exact name: chosen 'Rialto Building' 186.3m from offset NRHP point, area 2252.1m2, bbox 57x58m (merged complex incl. theatre/courtyard); nearer fragments north of Congress rejected. identity_held: NRHP point offset ~186m north; GERS shared/merged with Rialto Theatre 03000909, modelled commercial/apartment U only, shrunk within footprint.
Anchor = footprint ring vertex-mean (-110.96665175, 32.22180898), never the NRHP point
(-110.96742977799994, 32.22365302900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 50×42 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.62, 0.32, 0.24, 1], roof [0.6, 0.32, 0.2, 1], accent [0.93, 0.88, 0.76, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 7.6 m /
total 8.6 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/3/3/2=2.80 HELD): north bar recomposed as taller (9.2 m) red-brick end blocks with cream parapet caps flanking a centre apartment zone recessed to v=17.2 behind a legible balcony -- slab, green planter wall with planter boxes, green trellis columns/beam and correctly-sloping mission-tile shed roof (high at wall, low at front); paired upper windows on both end blocks, apartment doors visible behind the balcony; cream piers between the ten Congress bays with tile-diamond medallions (discs approximating diamonds); flat roofs pale composition (trim) inset, not red slabs. Accent is dark green so balcony/trellis read green while glass stays dark -- documented pale green is compromised to keep glass legible with only four materials. Regression vs stage 3: ten-bay/six-bay rhythms kept; footprint fit remains merged-complex limited. Palette wall red brick, roof mission tile, accent dark green glass/trellis, trim cream/composition.

## Judge reviews

# Judge review — 03000908 Rialto Building (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: uniform-height U-shaped block misses the documented composition of taller red-brick end blocks flanking a recessed apartment zone behind a trellised balcony.
footprintProblem: merged

Critique: Ten Congress commercial bays and six west bays are counted correctly and a balcony rail/trellis roof is attempted, but in render the visible walls are largely blank, upper paired 9/1 windows appear only at the ends, and pale-green balcony walls/planters and cream piers/tile diamonds are absent from the palette. Footprint is the merged 57x58 m complex shared with 03000909 (NRHP point ~186 m north, exact name, identity_held); this model occupies only part of it, so footprint fit is low despite correct identity.

Regression/detail check: Commercial bay rhythm is regular; detail check: balcony trellis/rail present in code but not legible, no signage invented, tile-diamond ornament missing.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: visible side/rear walls remain largely blank and the recessed balcony/trellis zone is small and dark, so the pale-green balcony walls, planters and cream tile-diamond piers do not read as documented
footprintProblem: merged

Critique: Stage-5 fix verified: taller red-brick end blocks with cream caps flank a recessed centre apartment zone behind balcony slab, planter wall/boxes and trellis with sloping mission-tile shed roof; ten Congress bays with cream piers/tile-diamond discs and paired upper windows on end blocks; flat roofs pale composition. Accent dark green compromises documented pale green to keep glass legible. Footprint is the merged 57x58 m complex shared with 03000909, model occupies only part, so footprint honestly capped at 2.

Regression/detail check: Regression vs stage 3: ten-bay/six-bay rhythms kept, uniform-height U-block corrected; detail check: balcony/trellis present, tile diamonds approximated as discs, no invented signage.
