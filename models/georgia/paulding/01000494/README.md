---
nrhp_ref: 01000494
name: Hiram Colored School
state: georgia
county: paulding
city: Hiram
address: W of GA 92 bet. jct. of Fitzgerald and Ragsdale Sts.
gers_id: e9f875d8-4d8b-4c7d-be56-6462e266a1fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.75987016
lat: 33.88152999
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000494
sculpt: sculpt.py
anchor:
  lon: -84.75987016
  lat: 33.88152999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007e50bc6fa13055c050583dbbd7f04040b3f0506fa13055c020ce6850d9f04040e26eb5f3a23055c0494d1652d9f04040a1ad39f6a23055c00ba47a21d3f040404ee3288aa13055c0e124cd1fd3f040404ee3288aa13055c0461850b9d3f0404037d208eca03055c0b15879b8d3f040400d535beaa03055c050583dbbd7f040407e50bc6fa13055c050583dbbd7f04040
  bbox:
  - -84.7599464
  - 33.881443
  - -84.7598215
  - 33.8816321
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000494 — Hiram Colored School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.4 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1930 Rosenwald two-teacher school, one-story wood-frame weatherboard, asymmetrical massing, metal hipped roof with exposed rafter tails/overhanging eaves, interior chimney, integral front porch on brick pier and brick column, continuous brick foundation, two 22x30 ft classrooms with 12 ft ceilings, industrial room 10x20 ft on east side with entrances to front porch/vestibule, historic window openings (original sash replaced). Photos 1-2 viewed (white weatherboard, front porch with brick supports, large classroom windows, raised brick foundation).

## Match decision

Chosen GERS `e9f875d8-4d8b-4c7d-be56-6462e266a1fb` v2, score 47.9, dist 7.2 m,
area 217.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 47.9 (>=34), dist 7.2 m, name The Hiram Rosenwald School & Museum, margin 45.9; footprint main block plus east industrial/porch projection.
Anchor = footprint ring vertex-mean (-84.75987016, 33.88152999), never the NRHP point
(-84.76002454399998, 33.88144996300008). Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 4.3 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.88, 0.86, 0.8, 1], ROOF [0.55, 0.57, 0.58, 1],
ACCENT [0.4, 0.28, 0.2, 1], texture wood. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: Rosenwald classroom window banks (grouped tall sash) on west/east/north/south, whiter weatherboard. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/4/3/3/4 = 3.4, HELD. Remaining largest discrepancy: roof planes intersect awkwardly over porch/east room. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 01000494 Hiram Colored School

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: large classroom window banks are absent — only small single windows on the main elevations
footprintProblem: none

One-story weatherboard massing, hipped metal roof, integral front porch on brick supports, raised brick foundation and interior chimney follow Photos 1-2. But the Rosenwald classroom glazing that defines the elevations is missing, roof planes intersect awkwardly over the porch/east industrial room, and walls render tan rather than white weatherboard. Regression/detail: porch and foundation are correct features, no invented ornament; window regularity is moot where the documented banks are not modelled.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: Rosenwald classroom window banks (grouped tall sash) on west/east/north/south, whiter weatherboard. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: roof planes intersect awkwardly over porch/east room
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: roof planes intersect awkwardly over porch/east room and classroom banks render as irregular X-braced openings; walls tan not white weatherboard
footprintProblem: none

One-story weatherboard massing, hipped metal roof, integral porch on brick supports, raised foundation and chimney follow Photos 1-2; stage-5 added Rosenwald window banks absent at stage-3. Banks lack regular tall-sash legibility, foundation band over-tall in reverse view, whiter color not achieved in render. Regression/detail: porch/foundation correct, no invented ornament; window regularity is the regression risk.
