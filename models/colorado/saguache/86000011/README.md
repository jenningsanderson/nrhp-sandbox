---
nrhp_ref: '86000011'
name: Creststone School
state: colorado
county: saguache
city: Crestone
address: Cottonwood St. and Carbonate Ave.
gers_id: 0f824821-9a4e-43fe-93bb-e730aa5b5781
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.7000088
lat: 37.9965747
eave_height_m: 3.9
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000011
sculpt: sculpt.py
anchor:
  lon: -105.7000088
  lat: 37.9965747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df516342cc6c5ac0f0390bd693ff424061890794cd6c5ac06db713db93ff4240e42208a1cd6c5ac0714bf5ae8bff424062eb634fcc6c5ac0f4cdeca98bff4240df516342cc6c5ac0f0390bd693ff4240
  bbox:
  - -105.7000506
  - 37.9964497
  - -105.699967
  - 37.9966997
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000011 — Creststone School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

One-story two-room frame front-gable, projecting gabled vestibule/cloakroom entrance raked blocking head; unusual length 88ft seven bays, front south section 1880s 38x20.5ft cedar pilings, rear north 1901 addition three windows each side; each side seven double-hung 2/2 wood sash rake trim; roof wood shingles now asphalt; ten-foot ceilings, brick chimney; bell tower north dismantled (not modelled), woodshed/outhouses not modelled. Note census name Creststone, text Crestone.

## Match decision

Chosen GERS `0f824821-9a4e-43fe-93bb-e730aa5b5781` v1, score 29.6, dist 10.4 m,
area 195.6 m², sources Microsoft ML Buildings. score29.6 dist10.4m area196m2 27.6x7.1m matches 88x20.5ft (26.8x6.3m); 124m2 candidate east rejected shorter; assumptive <=25m.
Anchor = footprint ring vertex-mean (-105.7000088, 37.9965747), never the NRHP point
(-105.69985018199998, 37.99657409900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.8×6.3 m block on footprint axes (u at 89°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 3.9 m / total 6.0 m from nomination form and photo proportion.
Wall [0.84, 0.8, 0.72, 1] roof [0.4, 0.36, 0.32, 1] accent [0.6, 0.45, 0.32, 1] texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 86000011 Creststone School (saguache, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 4/3/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Long seven-bay form is right but side windows are fewer than seven per side and projecting gabled vestibule is barely legible at far end.
footprintProblem: none

Closest so far; footprint 27.6x7.1 vs 88x20.5ft text good, assumptive match. White wood palette plausible. Add full bay rhythm and vestibule to pass.
