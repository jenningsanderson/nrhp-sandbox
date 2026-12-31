---
nrhp_ref: '82000345'
name: Bliss, F. T., House
state: idaho
county: gem
city: Emmett
address: E. 2nd and McKinley Sts.
gers_id: beb7d07e-7d0f-4820-acb0-ab95958cdb93
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.496274167
lat: 43.873084667
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000345
sculpt: sculpt.py
anchor:
  lon: -116.496274167
  lat: 43.873084667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000679c86a8c21f5dc044faedebc0ef45407fde54a4c21f5dc02158552fbfef4540e4d70fb1c11f5dc0f2d3b837bfef45406d8d08c6c11f5dc0a29a92acc3ef4540e36f7b82c41f5dc031276893c3ef45402a36e675c41f5dc0a30227dbc0ef4540679c86a8c21f5dc044faedebc0ef4540
  bbox:
  - -116.496369
  - 43.873022
  - -116.496197
  - 43.873159
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000345 — Bliss, F. T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match after rejecting nearest shed. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1909 one-and-a-half-story bungaloid-eclectic house, rectangular body long side/entrance and lateral ridge to street (north), rough-cut random-coursed stone first story, deeply flared shingled upper half-story with subsidiary front wall-dormer gable and side gables, low-pitched gables with raked eaves on figure-four brackets, exposed notched rafters, gabled entry porch slightly left of center crossing facade to sun porch ending in glassed polygonal gazebo at left front corner, stone porch supports, triple sash in gables, ABAB broad/narrow first-story window band, stone side/rear porches, two stone chimneys. Photo 1 from north viewed.

## Match decision

REJECTED nearest 5440aab8 32.4m2 shed/garage 0.9m at NRHP point - too small for house (outbuildings noted in nomination). Chosen beb7d07e 150.1m2 true dist 18.4m west, L-outline house+rear wing, assumptive <=25m flagged; 715629df 300m2 20.7m north rejected (oversize, across 2nd St from SW-corner location). True distances recomputed; original score/distM not trusted.
Chosen GERS `beb7d07e-7d0f-4820-acb0-ab95958cdb93` v2, true dist 18.4 m, area 150.1 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.496274167, 43.873084667), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×15.1 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.62, 0.55, 0.47, 1], roof [0.38, 0.33, 0.28, 1], accent [0.85, 0.8, 0.7, 1], texture stone.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): stone first story vs flared shingled half-story split by material/story, front wall-dormer with triple sash, side dormers, glassed polygonal gazebo + sun porch, ABAB window band, brackets. Identity remains assumptive (18.4 m, nearest shed rejected) - footprint-fit cap noted honestly. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): main roof lower pitch/thin eave (no dominating slab), thinner flared shingle skirt with trim split band over stone first story; dormer/porch/rear roofs thinned. Unsure-match identity cap (2) remains honest. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 82000345 Bliss, F. T., House (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Assumptive match (150.1 m2, 18.4 m, nearest shed rejected) plus a single oversized roof slab; stone first story vs flared shingled half-story, gazebo sun porch and wall dormer do not read
footprintProblem: unsure-match

Photo: 1.5-story stone/shingle bungaloid house with front dormer gable, entry porch to polygonal gazebo, two stone chimneys. Model has chimneys and porch steps but silhouette is a generic hip slab. Fix: verify identity, split materials by story, add dormer/gazebo/brackets.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: polygonal gazebo, wall dormer, ABAB band, brackets and two chimneys now read vs stage-3 generic slab, but one oversized roof slab still dominates and stone first story vs flared shingled half-story is not split in material/form
footprintProblem: unsure-match — assumptive 18.4 m choice after rejecting nearest shed; identity/parcel not verified, capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: polygonal gazebo, sun porch/steps, wall dormer and brackets read with no regression, but oversized low roof slab still dominates, openings are sparse and stone first story vs flared shingled half-story split remains weak
footprintProblem: unsure-match — assumptive 18.4 m choice after rejecting nearest shed; identity/parcel not verified, capped at 2
