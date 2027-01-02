---
nrhp_ref: '76000162'
name: Hall Cabin
state: north-carolina
county: swain
city: Fontana
address: 15 mi. NE of Fontana in Great Smoky Mountains National Park
gers_id: bb0445ef-2a25-4e43-a75c-c6de9834fe3d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; score 29.3 dist 29.9m below thresholds; identity rests on exact
  OSM name 'Kress / Hall Cabin' + size
lon: -83.67909238
lat: 35.52038045
eave_height_m: 2.9
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000162
sculpt: sculpt.py
anchor:
  lon: -83.67909238
  lat: 35.52038045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f9307bd976eb54c080d591239dc2414064b6bf0e77eb54c04639e2da9ac2414065ea09a675eb54c0cf64a4839ac24140c4c4307175eb54c0090154cc9cc24140f9307bd976eb54c080d591239dc24140
  bbox:
  - -83.6791417
  - 35.5203404
  - -83.6790431
  - 35.5204205
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; score 29.3 dist 29.9m below thresholds; identity rests on
    exact OSM name 'Kress / Hall Cabin' + size
  sculptor_agent: 8243f029-3be0-44d7-8209-f03ef0cb9e83 S1
  judge_agent: f952a8a4-8230-4f17-b189-5644d676edf5 J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000162 — Hall Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS nomination text read and Photos PDF viewed (front from southwest, July 1973). 1910, 24x17 ft, 1.5-story split hewn-log cabin, dovetail corners, board-and-batten gable ends, asbestos-shingle gable roof, 6 ft front porch on log posts, masonry piers, five windows, three doors, no chimney. Mapillary not used.

## Match decision

Sole candidate, OSM name 'Kress / Hall Cabin' (name-sim 0.77), score 29.3, dist 29.9 m, area 61.7 m2. Below score>=34 / dist<=25 thresholds, but exact name + size (cabin+porch) make identity defensible; flagged identity_held. Anchor is footprint vertex-mean, NRHP point is ~30 m away.
Anchor = footprint ring vertex-mean (-83.67909238, 35.52038045), never the NRHP point [-83.67943377399996, 35.520225749000076].

## Model / stages / palette / heights

1. Massing: log block raised on piers (u -81.5deg along long front), gable roof, porch deck/shed roof. 2. Openings: front/rear doors, documented windows, attic gable lights. 3. Refinement: log porch posts, masonry piers, steps; no chimney per text. Palette dark log brown, grey-brown asbestos roof.

Gaps/inference are flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 76000162 Hall Cabin (independent judge J1, NC tranche-3)

Scores: 3/2.5/3/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Openings do not match the nomination count or placement — model has six windows and two doors, text documents five windows (two attic 6-light, 4/4 north, 3/3 and 6/6 east) and three doors (east main, north-wall and west-wall of the north room); the model conflates the north/west doors and windows into a generic front/back rhythm.
footprintProblem: unsure-match

Evidence: real NPS nomination text and Photos PDF in cache (front from southwest, July 1973, per README); judged against Section 7 text in cache-t3-s1/76000162.txt. Documented size 24x17 ft plus 6 ft front porch, 1.5 stories.

Critique (massing/roof, openings/bays, features, materials/color, footprint fit):
- Massing/roof 3: 1.5-story gable-roofed log block raised on piers with full-front porch and shed porch roof — right form, no chimney correctly. But the block+porch is stretched to a 7.8x7.8 m square: porch is 2.7 m deep vs documented 6 ft (1.83 m) and length 7.8 m vs 24 ft (7.32 m); eave 2.9 m/total 5.0 m inferred from photo proportion.
- Openings/bays 2.5: see largest discrepancy. Front door+two windows roughly echoes the east front, and both gable attic lights are present, but an extra rear window and an extra gable-end ground window are invented while the third door is missing; sash patterns (4/4, 3/3, 6/6) are not distinguished.
- Features 3: log porch posts (four), masonry piers and raised porch deck present; piers are oversized dark blocks, steps are assumed, and the identity details — split hewn-log walls with dovetail-notched corners and board-and-batten gable ends — are not modelled as distinct features.
- Materials/color 3: dark log-brown walls and grey-brown asbestos-shingle roof are plausible, but wall texture is clapboard, not hewn log, and gable ends share the wall material instead of board-and-batten.
- Footprint fit 2.5: sole candidate with exact OSM name 'Kress / Hall Cabin' makes identity defensible, but score 29.3/dist 29.9 m is below the usual thresholds (identity held, as sculptor flagged) and the 61.7 m2 footprint is larger than the documented cabin+porch (~51 m2), which the model fills by inflating the porch. Hence unsure-match; publishable as held, no leaveOffMap.

Regression/detail check: stage-3 adds posts/piers/steps only, no complexity without evidence. Windows are regular in shape but wrong in count/placement (above) — a detail regression against the text, not a geometry tangle. Silhouette: steep gable, porch shed roof, no chimney/dormer/signage/spire — correct; oversized piers are the main silhouette exaggeration. Render viewed; colours judged from sculpt.py.
