---
nrhp_ref: '78000908'
name: Biddle House
state: delaware
county: new_castle
city: St. Georges
address: S of St. Georges on U.S. 13
gers_id: a3013b19-3761-43fb-a341-d699bd8a0d77
overture_version: 2
status: finished
lon: -75.64765475833333
lat: 39.52385029166667
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000908
anchor:
  lon: -75.64765475833333
  lat: 39.52385029166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ba281f2771e952c0c9b5fc1b0fc3434013fbbac271e952c0637ac2120fc3434072480fe871e952c016f1e72510c343405abbed4273e952c0229fa1c90fc3434018cc5f2173e952c0c9b5fc1b0fc343407c5aeac575e952c0169bfb500ec3434053680f6a75e952c0a1e69ab80bc34340c43afa0475e952c0ad4c9dec0bc34340834b6ce374e952c0891a96500bc343409c7f057a72e952c06be745370cc343408a2b1d6272e952c0958098840bc34340f08398f070e952c000790a140cc34340ba281f2771e952c0c9b5fc1b0fc34340
  bbox:
  - -75.6478133
  - 39.5237828
  - -75.6475183
  - 39.5239303
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000908 — Biddle House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'grown from a one-room-plan plank house to the extended rambling two-story structure'; earliest plank section with 'western gable interior end chimney', south doorway and six-over-six sash, north bowed window; 'federal two-story, three-bay, nogged braced frame side hall plan house' added against west gable, west gable interior end chimney; later Victorian wings. Photos 1-2 viewed: weatherboard/shingle walls, standing-seam metal gable roof, long south porch, one-story east wing, three brick chimneys.

## Match decision

Top candidate accepted: exact Overture name 'Biddle House', score 59.6, dist 5.4 m, area 275.7 m2, name-sim 1.00. Footprint is the whole rambling house including porches/wings; phase split inferred.
Chosen GERS a3013b19-3761-43fb-a341-d699bd8a0d77 v2, score 59.6, dist 5.4 m,
area 275.7 m2, Overture height 4.18404483795166, name 'Biddle House',
evidence ['dist 5.4m', "name-sim 1.00 'Biddle House'"]. NRHP point [-75.64750935099994, 39.523757584000066] (never the anchor).
Anchor = footprint ring vertex-mean (-75.64765475833333, 39.52385029166667), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: Long two-story weatherboard main range under metal gable roof (plank + federal sections), lower east wing, long south shed porch on posts, north entry porch, brick end/ridge chimneys, six-over-six sash.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (wood), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.6 m. Two-story rambling frame house eave 5.8 m, metal gable ridge 8.6 m (Photos 1-2; Overture height 4.2 m below ridge).

## Uncertainties

Phase boundaries within footprint inferred from text/photos; bow window modelled as shallow north projection; deteriorated 1978 condition not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

## Stage 5 fix (HELD, judge NJ15 largest discrepancy)
Late two-story north wing modelled on the facade (footprint north bump
u~1-8, gable end north, paired sash per floor, attic window, bowed
window bay on its east side) replacing the low one-story trim block.
Square-columned facade porch added along the north facade west of the
wing, wrapping the west gable end (square posts, shed roofs). Dominant
full-length south porch removed; replaced by the documented one-story
shed-roofed wing against the south wall of the phase-3 east wing only.
East wing lowered (eave 4.2 m / ridge 6.2 m) against the main range.
Regression check: regular six-over-six rows retained, no invented
complexity, silhouette now reads north wing + facade porch.
`candidate.gltf` = `rounds/stage-5.gltf` (cmp-verified), render
checked. Pending independent re-judge; status remains held.

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000908 Biddle House
Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: The late two-story north wing and square columned facade porch are replaced by a low one-story trim block, while a full-length south porch dominates the rear.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Long two-story weatherboard range under a standing-seam metal gable, lower east wing, three brick chimneys and regular six-over-six sash rows are recognisable against Photos 1-2, with no window-regularity regression. Features fall short: Section 7's two-story north facade wing, wrapping square-columned porch and bowed north window are not legible (shallow low block with a row of tall windows instead), phase breaks between plank/federal/Victorian sections are smoothed into one range, and the east wing reads too tall against the one-story shed wing in Photo 2. Materials from palette/baseColor (wood texture WALL 0.72/0.68/0.60, grey metal roof 0.42/0.44/0.46; renderer beige not penalised) are plausible for weatherboard/shingle.
Identity: Confirmed — exact Overture name 'Biddle House', footprint is the whole rambling house including wings/porches; phase split inside it is inferred.

# Re-judge NR15 (separate judge, did not sculpt/fix) — 78000908 Biddle House, stage-5
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Plank/federal/Victorian phase breaks are still smoothed into one long range, and the bowed north window is barely legible.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 addresses the NJ15 defect — two-story north wing with gable end and paired sash, square-columned facade porch wrapping the west gable, full-length south porch removed in favour of the documented south shed wing, east wing lowered; render reads as the rambling two-story weatherboard house of Photos 1-2 with three brick chimneys and regular six-over-six rows, no regression. Materials from palette/baseColor (wood WALL 0.72/0.68/0.60, grey metal roof 0.42/0.44/0.46; renderer beige not penalised).
Identity: Confirmed — exact Overture name 'Biddle House'; footprint is the whole rambling house including wings/porches, phase split inside it inferred.
