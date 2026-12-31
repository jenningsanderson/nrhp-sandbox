---
nrhp_ref: '80001311'
name: Hosford, Emmett, House
state: idaho
county: custer
city: Challis
address: 3rd St.
gers_id: f530c7b9-e5d7-4e7a-936e-2eab0cdbc955
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23620424
lat: 44.50604664
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001311
sculpt: sculpt.py
anchor:
  lon: -114.23620424
  lat: 44.50604664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000055dae21a1f8f5cc0788b76cbc440464032f092ee1d8f5cc0e3f9b1eec44046401b1021ae1c8f5cc0a1664815c5404640ebb996da1c8f5cc005680014c8404640f0e3c3471f8f5cc0704c05cbc740464055dae21a1f8f5cc0788b76cbc4404640
  bbox:
  - -114.2362842
  - 44.5060057
  - -114.2361255
  - 44.5061059
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001311 — Hosford, Emmett, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/2/3/4/3 = 3.00 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne / colonial revival house, intersecting gabled ells extending in long saltbox slope to rear, one-story hip-roofed porch in corner between ells on turned pillars, heavy eave/gable-return/window-head molding, thin clapboard fading white, one-over-one/four-pane/tripartite windows, south gable hip-roofed bay, brick chimney, picket fence (not modelled). Photo from northwest: tall gable, external chimney left, porch right.

## Match decision

Chosen f530c7b9 v2 score52.6 dist2.4m area120m2 12.6x11.1m name-sim 'Emmett Hosford House', margin over 873eda59. Rejected Bill Chivers fragment/house south.
Anchor = footprint ring vertex-mean (-114.23620424, 44.50604664), never the NRHP point (-114.23616161799998, 44.50612616500007).
Overture 2026-12-16.0, GERS f530c7b9-e5d7-4e7a-936e-2eab0cdbc955 v2, score 52.6, dist 2.4m, area 119.7m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 11.8x10.6m at offset (0,0.8) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 5.6m / total 8.0m from nomination form and photo proportion.
Wall [0.9, 0.87, 0.8, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Rear saltbox slope approximated; bay/porch placement from text+photo. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Intersecting ells + long saltbox rear slope rebuilt, south hip-roofed bay projecting with tripartite one-over-one windows, regular sash rhythm both floors, tapered external chimney (stacked sections), square porch pillars with brackets.
footprintProblem: none.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 3.20 HELD (JUDGE.md). Corner porch moved east of the bay so tripartite bay reads uncovered (side bay windows added), tapered external chimney darkened/widened with cap, ell/saltbox overhangs and slope reduced.
footprintProblem: none.

## Judge reviews

# Judge review — 80001311 Hosford, Emmett, House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Intersecting ells/saltbox rear slope collapse into boxy masses; south hip-roofed bay and tripartite windows are barely legible and openings are sparse.
footprintProblem: none

## Assessment
Named match is strong; tall gable, corner porch, external chimney and white clapboard present, chimney too thin/untapered.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Rebuild ell/saltbox geometry, projecting bay, regular one-over-one/tripartite rhythm, tapered external chimney, porch pillars.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Intersecting ells, saltbox slope and tripartite bay are present but boxy, and the external chimney reads as a pale internal stack.
footprintProblem: none

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Ells, saltbox slope, tripartite bay and corner porch are present without stage-5 regression, but masses stay boxy and the external brick chimney is thin/pale rather than full-height tapered.
footprintProblem: none
