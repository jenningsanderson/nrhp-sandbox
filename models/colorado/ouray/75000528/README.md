---
nrhp_ref: '75000528'
name: Ouray City Hall and Walsh Library
state: colorado
county: ouray
city: Ouray
address: 6th Ave. between 3rd and 4th Sts.
gers_id: 80c29fc5-bab2-4496-9a27-e6acea9a95cd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.67057633333333
lat: 38.023037333333335
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000528
sculpt: sculpt.py
anchor:
  lon: -107.67057633333333
  lat: 38.023037333333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f71e2e39eeea5ac086ab0320ee0243406cb07092e6ea5ac086ab0320ee0243406cb07092e6ea5ac0ca5356d3f5024340280b5f5febea5ac0ca5356d3f5024340280b5f5febea5ac01ee21fb6f4024340f71e2e39eeea5ac01ee21fb6f4024340f71e2e39eeea5ac086ab0320ee024340
  bbox:
  - -107.67079
  - 38.022892
  - -107.670323
  - 38.023127
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000528 — Ouray City Hall and Walsh Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint; post-fire abbreviated tower differs from nomination form modelled. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Stone/brick first story (cut coursed native sandstone + local brick), main floor semicircular arches radiating brick voussoirs; second story Walsh Library/gym wood ornament simulating stone, boxed cornice frieze/brackets, inset balcony under wide pediment on 4 Ionic columns centering front, three pedimented windows; bell/clock tower to rear of pediment, hexagonal open arched bell tower finial/urn, gold cupola, reduced Independence Hall reproduction. Note in file: 2000 fire, upper story rebuilt without Independence Hall facade, abbreviated tower/new clock salvaged bell - model nomination form, flagged.

## Match decision

Chosen GERS `80c29fc5-bab2-4496-9a27-e6acea9a95cd` v2, score 90.0, dist 0.0 m,
area 1012.5 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score90 area1012m2 named Ouray Community Center, 41x26m merged with later community-center mass; model historic block inside footprint.
Anchor = footprint ring vertex-mean (-107.67057633333333, 38.023037333333335), never the NRHP point
(-107.67059215499995, 38.02302707800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.0×20.0 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 8.2 m / total 9.4 m from nomination form and photo proportion.
Wall [0.66, 0.42, 0.32, 1] roof [0.45, 0.38, 0.28, 1] accent [0.9, 0.87, 0.8, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 75000528 Ouray City Hall and Walsh Library (ouray, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2/2/1.5/3/2 = 2.10
Verdict: HELD
Largest discrepancy: Wide pediment on Ionic columns, inset balcony, three pedimented windows and hexagonal bell/clock tower of nomination form are absent; model is a huge plain hip-roof block with a tiny tower.
footprintProblem: merged

NPS photo p1 shows post-2000-fire abbreviated form (caption says old photo included for restoration visualization); judged against nomination form README claims to model. Footprint merged with community center. Fix front pediment/colonnade/tower scale.
