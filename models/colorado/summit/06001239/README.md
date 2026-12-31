---
nrhp_ref: 06001239
name: Montezuma Schoolhouse
state: colorado
county: summit
city: Montezuma
address: 5375 Webster St.
gers_id: a8251b06-ccc4-49db-bfe3-2bd488fec54d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.866531725
lat: 39.581585625
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001239
sculpt: sculpt.py
anchor:
  lon: -105.866531725
  lat: 39.581585625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000238216b776775ac03da87ae871ca4340d5e76a2b76775ac0b5125f926fca43401eb7a9cb73775ac0d82ac1e270ca434036b1c05774775ac0f57fb33973ca4340238216b776775ac03da87ae871ca4340
  bbox:
  - -105.8666208
  - 39.5815299
  - -105.8664426
  - 39.5816414
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001239 — Montezuma Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; reassigned candidate by size/orientation. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1884 one-story clapboard school 24x30ft stone rubble foundation metal front-gable roof, three 4/4 windows north+south, west entry door/transom front-gabled vestibule centered three steps single window south side vestibule, rear shed appendage storage/coal + attached privies, sheet-metal flue center, small open bell tower pyramidal roof four posts straddling ridge west end. Photo 1 viewed white siding, metal roof, vestibule, bell tower, three side windows.

## Match decision

Chosen GERS `a8251b06-ccc4-49db-bfe3-2bd488fec54d` v4, score 16.6, dist 23.4 m,
area 111 m², sources Microsoft ML Buildings. REJECTED top candidate 38m2 8.2x4.5m too small for 24x30ft school; chosen candidate2 score16.6 dist23.4m 111m2 13.2x8.4m E-W axis converges school+vestibule+rear appendages. Assumptive size/orientation reassignment flagged.
Anchor = footprint ring vertex-mean (-105.866531725, 39.581585625), never the NRHP point
(-105.86686922499996, 39.58168785100003).

## Model / stages / palette / heights

1 white front-gable block ridge along u + rear shed; 2 three windows each side, west vestibule door; 3 bell tower posts/pyramid, flue, steps. Palette white/metal grey.

Heights eave 3.4 m / total 5.8 m: Eave 3.4/total 5.8m, bell tower 8.2m photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 06001239 Montezuma Schoolhouse (summit, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Bell tower and front-gable form present, but three windows per side are reduced to two, vestibule/rear shed roofs are garbled, and chosen footprint identity is assumptive reassignment.
footprintProblem: too-big

Top candidate rejected too small; chosen 111m2 vs 24x30ft school plus appendages. White clapboard/metal roof palette correct.
