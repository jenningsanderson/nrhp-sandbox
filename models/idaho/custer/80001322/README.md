---
nrhp_ref: '80001322'
name: Wilkinson, Clyde, House
state: idaho
county: custer
city: Challis
address: 9th St.
gers_id: 90ee3f01-bdc4-412e-9322-8df1ebb1279e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23032983333333
lat: 44.50697466666667
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001322
sculpt: sculpt.py
anchor:
  lon: -114.23032983333333
  lat: 44.50697466666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bdc62e51bd8e5cc0ccd24ecde54046404aeb6f09c08e5cc019709692e540464009fce1e7bf8e5cc068757286e24046401d03b2d7bb8e5cc05cc7b8e2e24046408e76dcf0bb8e5cc097917a4fe5404640d508fd4cbd8e5cc055a2ec2de5404640bdc62e51bd8e5cc0ccd24ecde5404640
  bbox:
  - -114.230471
  - 44.506913
  - -114.230215
  - 44.507013
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001322 — Wilkinson, Clyde, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/2/3/4/3 = 3.00 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half-story white frame house, jerkin-head gable roof, colonial revival details, gable-front with hip-roofed enclosed porch (six-pane windows, eight-pane transom door, paneled columns), pediment over porch door, offset wrap-around enclosed porch south, one-over-one sash molded heads, central corbelled brick + 1950s stone chimneys, sheet-metal roof over shingles. Photos SW/W: jerkinhead gable, enclosed porch front.

## Match decision

Chosen 90ee3f01 v4 score37.3 dist2.7m area189m2 bbox20.3x11.1m, margin over distant named blocks. Modelled main house east + enclosed porches west/south within footprint.
Anchor = footprint ring vertex-mean (-114.23032983333333, 44.50697466666667), never the NRHP point (-114.23046438699998, 44.506888325000034).
Overture 2026-12-16.0, GERS 90ee3f01-bdc4-412e-9322-8df1ebb1279e v4, score 37.3, dist 2.7m, area 189.1m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 12.6x10.2m at offset (2.6,-1.0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.7m / total 6.4m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.58, 0.56, 0.52, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Wrap porch extent estimated; jerkinhead approximated by gable + hip caps. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Jerkin-head rebuilt as single clipped-hip jerkin-head roof (no flying planes), enclosed-porch glazing regularised (four six-pane shop windows south, flanking west), eight-pane transom door, paneled columns, pediment over porch door.
footprintProblem: none.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 3.40 HELD (JUDGE.md). West enclosed porch raised with larger glazing/door and corrected outward face, enlarged layered pediment and paneled corner columns, jerkin-head clipped gable-end walls (upper west window now on solid wall), dark central chimney.
footprintProblem: none.

## Judge reviews

# Judge review — 80001322 Wilkinson, Clyde, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Jerkin-head roof is a tangle of flying hip/gable planes and enclosed-porch six-pane windows are sparse, so the gable-front enclosed porch does not read.
footprintProblem: none

## Assessment
White one-and-a-half-storey house, two chimneys, enclosed front/wrap porches present within footprint.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Rebuild clean jerkin-head geometry, regular enclosed-porch glazing/transom door/paneled columns, pediment.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Jerkin-head roof and enclosed-porch glazing now read, but gable-front porch hierarchy and pediment remain token-sized on a long low mass.
footprintProblem: none

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Jerkin-head roof, enclosed-porch glazing and pediment read better than stage-5, but six-pane porch windows are oversized single panes and pediment/columns remain token on the long low mass.
footprintProblem: none
