---
nrhp_ref: 84000519
name: High Tops School
state: new-hampshire
county: cheshire
city: Westmoreland
address: Reynolds and River Rds.
gers_id: 5cced236-1c84-4f93-bcd4-80c2b360a473
overture_version: 4
status: finished
held_reason: null
lon: -72.487580775
lat: 42.96258055
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000519
sculpt: sculpt.py
anchor:
  lon: -72.487580775
  lat: 42.96258055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004b4a8b44321f52c0afec82c1357b45406f206e98321f52c07286e28e377b4540dec9a7c7361f52c056174bec357b4540f0935973361f52c0927deb1e347b45404b4a8b44321f52c0afec82c1357b4540
  bbox:
  - -72.4877185
  - 42.9625281
  - -72.4874431
  - 42.962633
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 84000519 — High Tops School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1846-remodelled 1.5-story rectangular framed school about 25x29ft on split granite, asphalt gable roof, east gable facade as tetrastyle temple: four broad pilasters, recessed central porch, single 6/6 window each side, deep entablature/projecting cornice, closed pediment clapboard tympanum; low gable-roofed woodshed/privy wing attached south; north 3 large 6/6, west 3 windows + exterior brick chimney, south 2 windows. Photo 1 viewed: dark red walls, white pilasters/trim, flag at porch, wing left.

## Match decision

ASSUMPTIVE identity_held: top candidate 5cced236 133.8m2 dist8.9m score31.1 elongated footprint = school+attached wing; next 35.9m rejected as neighbour. No name/address in Overture; identity_held flagged.
Chosen GERS `5cced236-1c84-4f93-bcd4-80c2b360a473` v4, score 31.1, dist 8.9 m, area 133.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.487580775, 42.96258055), never the NRHP point (-72.48733620199994, 42.96259895400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 15°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.
5. Fix round (stage-5): woodshed wing shortened 11.8→7.0 m and lowered, school lengthened to documented ~29 ft, entry recessed behind pilaster plane between inner pilasters, closed clapboard pediment tympanum added proud of gable, exterior west chimney now brick-red (wall mat, was white accent), granite foundation band. Judge 3/4/3/3/3=3.2 HELD, footprintProblem merged — identity/footprint unchanged.

Heights eave 3.6 m / total 6.4 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000519 High Tops School
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Woodshed wing is as long as the school and temple porch is flush; shorten wing, recess entry between pilasters, and close the pediment tympanum.
footprintProblem: merged
East tetrastyle front with four pilasters, entablature, flanking windows and exact north/west/south window counts match the nomination.
School proportions are stretched (about 9.8 x 6.4 m versus documented roughly 25 x 29 ft) and attached wing dominates the elongated footprint.
Exterior west chimney is white accent instead of brick, weakening materials despite dark-red walls/white trim in code.
Identity at 8.9 m is plausible as school plus wing merged; next candidate rejected as neighbour, but match remains assumptive.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Assumptive merged school+wing identity remains unverified, and school width 6.4 m is narrower than documented ~25 ft (7.6 m).
footprintProblem: merged
Stage-5 fixes verified in render/code: wing shortened to 7.0 m and lowered, entry recessed between inner pilasters, closed clapboard tympanum, brick west chimney and granite band; window counts regular, no regression vs stage 3.
Improvement from prior 3.2 to 3.8; tetrastyle temple front now reads clearly against the photo, footprint fit capped at 3 by the merged assumptive match.
