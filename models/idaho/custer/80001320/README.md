---
nrhp_ref: '80001320'
name: Stone and Log Building
state: idaho
county: custer
city: Challis
address: Pleasant Ave.
gers_id: f3b6fb8e-5531-4c93-bc84-652eaa980b82
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2358505
lat: 44.504325
eave_height_m: 2.9
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001320
sculpt: sculpt.py
anchor:
  lon: -114.2358505
  lat: 44.504325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b83f170d198f5cc0a5dc7d8e8f404640b83f170d198f5cc07db1f7e28b404640addf4c4c178f5cc07db1f7e28b404640addf4c4c178f5cc0a5dc7d8e8f404640b83f170d198f5cc0a5dc7d8e8f404640
  bbox:
  - -114.235904
  - 44.504269
  - -114.235797
  - 44.504381
publishable: false
footprint_problem: wrong-shape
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
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001320 — Stone and Log Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/3/3 = 3.00 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Stone and log structures connected by frame section: rhyolitic random-rubble stone building rough tuff quoins, deep-set south entrance wood lintel, north six-over-six window + door with keystoned relieving arches; hewn-log section square notching, unpeeled, six-light windows south/west, paneled south gable door; purlin roofs. Photo from southeast: log left, stone right, low gable/shed roofs.

## Match decision

Chosen f3b6fb8e v4 score37.7 dist2.3m area105m2 8.5x12.4m, margin over f444e4f0 narrow west strip. Modelled log (south) + stone (north) masses + connector within footprint.
Anchor = footprint ring vertex-mean (-114.2358505, 44.504325), never the NRHP point (-114.23593250599998, 44.50432009200006).
Overture 2026-12-16.0, GERS f3b6fb8e-5531-4c93-bc84-652eaa980b82 v4, score 37.7, dist 2.3m, area 105.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 8.2x12.0m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 2.9m / total 4.3m from nomination form and photo proportion.
Wall [0.72, 0.64, 0.52, 1] (baseColorFactor set), roof [0.48, 0.44, 0.38, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture stone.
Gaps: Two-section arrangement rotated to N-S footprint; photo E-W arrangement held for judge. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Sections rearranged side-by-side within N-S footprint (hewn-log west/left in dark roof-mat with chinking bands, rubble-stone east/right with quoins, frame connector between), log purlin gable + stone shed roof. Footprint shape still contradicts E-W photo arrangement.
footprintProblem: wrong-shape.

## Judge reviews

# Judge review — 80001320 Stone and Log Building

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Two sections are rotated to the N-S footprint against the E-W southeast-photo arrangement, and log/stone masses share similar tan colour with hip-like roofs instead of purlin gable/shed forms.
footprintProblem: wrong-shape

## Assessment
Log section with horizontal banding, stone section and connector are present at low scale; six-light windows/relieving arches weak.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Rotate/rearrange to photo if footprint allows, differentiate hewn-log vs rubble-stone materials, gable/shed purlin roofs.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Log/stone contrast now reads, but parallel long masses in the N-S footprint still contradict the E-W side-by-side photo arrangement.
footprintProblem: wrong-shape
