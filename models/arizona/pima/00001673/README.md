---
nrhp_ref: '00001673'
name: Todd, Charles S., House
state: arizona
county: pima
city: Tucson
address: 11511 E. Speedway Blvd.
gers_id: 1edd83cf-1d65-4d45-809d-8ee9a634d201
overture_version: 2
status: finished
held_reason: null
lon: -110.74656019
lat: 32.23686421
eave_height_m: 3.4
total_height_m: 3.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001673
sculpt: sculpt.py
anchor:
  lon: -110.74656019
  lat: 32.23686421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000004e82925dc4af5bc0462f59cb531e4040fa66f6d4c5af5bc0c9271a5a531e404077fb07ecc5af5bc0c93b8732541e40405364085bc7af5bc00b73ccc3531e4040b8713040c7af5bc0767176c6521e404028976b76c9af5bc0dcc6551b521e4040578e35c8c9af5bc066b098c7501e40400902bfa1cbaf5bc02437d439501e40409e7c7a6ccbaf5bc0fc33283f4e1e40409f1221bfc8af5bc06c8dad0c4f1e4040ed0b8dccc8af5bc0600d068d4f1e4040acf188c0c7af5bc030e58ddd4f1e4040edc90dd0c7af5bc0839b3171501e404072a02c21c4af5bc09b4d918d511e40404e82925dc4af5bc0462f59cb531e4040
  bbox:
  - -110.7468037
  - 32.2367629
  - -110.7463458
  - 32.2369445
publishable: true
footprint_problem: too-big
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001673 — Todd, Charles S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1941 Joesler Sonoran Revival, one story, long/low, mortar-washed burned adobe (greyish-beige), flat built-up roof, corbeled brick parapet, canales, metal casements, recessed entry with wrought-iron double gate under wood lintel, circular low-walled brick patio/fountain at front, courtyard patios rear. Photos PDF p.3 viewed (entry/patio); Section 7 read.

## Match decision

Chosen GERS `1edd83cf-1d65-4d45-809d-8ee9a634d201` v2, score 39.2, dist 0.8 m,
area 363.5 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 39.2, dist 0.8m, area 363.5m2, margin over 150.8m2 neighbour; footprint bbox 43x20m includes patios/garage additions, modelled house shrunk to 34x11m centred in footprint.
Anchor = footprint ring vertex-mean (-110.74656019, 32.23686421), never the NRHP point
(-110.74643044799996, 32.23684405400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 34×11 m on footprint axes
   (u at 8°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.72, 0.58, 0.42, 1], roof [0.45, 0.3, 0.22, 1], accent [0.25, 0.2, 0.16, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 3.4 m /
total 3.9 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/3/3/3=3.00 HELD): thin pale built-up-asphalt roof panels inset behind a raised corbeled parapet replace the thick brown slab; wall lightened to mortar-washed greyish-beige, accent darkened to near-black glass/iron. Recessed entry now has side cheeks, proud lintel and a barred wrought-iron double gate; entry/patio placed on the documented south main elevation; circular patio is a floor disc with segmented low ring wall and tiered fountain. Regression vs stage 3: same long low massing, eight-casement rhythm and centre entry gap kept; no dormers/chimneys invented. Palette wall [0.76,0.70,0.60] roof(pale asphalt) [0.55,0.52,0.48] accent(dark glass/iron) [0.16,0.14,0.12], trim cream corbel cap/canales.

## Judge reviews

# Judge review — 00001673 Todd, Charles S., House (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: flat roof reads as a thick brown slab and the recessed gated entry/circular patio do not read in the render, while the documented roof is built-up asphalt behind a corbeled brick parapet.
footprintProblem: too-big

Critique: Long, low one-story massing and centred shrinkage inside the 43x20 m patio/garage-inclusive footprint are right in plan. Eight front casements, canales, lintel, columns and circular patio/fountain are present in code, but openings render as sparse triangular shards and the entry gate is not legible. Palette wall is too saturated brown for mortar-washed greyish-beige adobe and roof brown misreads asphalt; judged from palette/README, renderer is texture-blind.

Regression/detail check: Window rhythm is regular with a clear centre entry gap, no invented dormers/chimneys; detail check: canales present, wrought-iron gate and corbelled parapet only weakly suggested, patio is a plain disc.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: casement openings still render as sparse triangular shards and the corbeled parapet/canales are only weakly legible at model scale
footprintProblem: too-big

Critique: Stage-5 fix verified in render (candidate = stage-5): thin pale built-up-asphalt roof inset behind raised parapet replaces the thick brown slab, wall is mortar-washed greyish-beige, and the recessed barred wrought-iron gate plus circular patio disc/ring wall/tiered fountain now read on the south elevation. Long low one-story massing is right; footprint still includes patios/garage so the modelled block is shrunk centred, capping footprint at 3.

Regression/detail check: Regression vs stage 3: eight-casement rhythm and centre entry gap kept, no invented dormers/chimneys; detail check: gate, lintel, canales and patio present, corbelled parapet suggested rather than articulated.
