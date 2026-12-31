---
nrhp_ref: '90001715'
name: Naaman's Creek School
state: delaware
county: new_castle
city: Claymont
address: Jct. of Philadelphia Pike and Darley Rd., Brandywine Creek
gers_id: fabe2192-4c9a-49b7-a7be-ce3349decd32
overture_version: 2
status: finished
lon: -75.45472942
lat: 39.804793870000005
eave_height_m: 4.3
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001715
anchor:
  lon: -75.45472942
  lat: 39.804793870000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000093ea96781bdd52c06a06a7f402e74340270692c11bdd52c08d2441b802e743401cd4d9241add52c0d167f62fffe643403bdf4f8d17dd52c00b60cac001e7434094dc611319dd52c09ecb796b05e74340a65e5c4f19dd52c015e86e3205e743408257cb9d19dd52c00fc9daf005e7434045ac0f351bdd52c0c2d5a65604e7434057bbdc161bdd52c093c7d3f203e743402df477a51bdd52c0524e0f6503e7434093ea96781bdd52c06a06a7f402e74340
  bbox:
  - -75.4548191
  - 39.8046627
  - -75.4545625
  - 39.8048688
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001715 — Naaman's Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "pair of one story, gable-front buildings joined at the sidewalls and held under a common roof that is double gabled at the front and pyramidal at the rear"
- "facade of the newer wing is recessed about eight feet while its gable roof extends forward to the plane of the other facade, creating an open porch" on "three square, wooden posts"
- "facade is symmetrically arranged with a center door and a two-over-two sash window on either side"; "two side walls of the building both have eight 1/1 sash windows"
- "Across the rear of both wings are two shed-roofed, frame additions ... German siding"; "exterior chimney interrupts the northeast edge of the roof. Below the cornice the chimney is stone; above, it is brick."
- Photos ph01 side/front, ph03 facade, ph09 side/chimney, ph11 rear pyramidal roof.

## Match decision

Top candidate chosen: Overture name 'Claymont Stone School' (same building, alternate name), score 48.2, dist 4.9 m, area 278.9 m2. Footprint rectangle + rear strip matches double-wing + rear additions. Identity confident.
Chosen GERS fabe2192-4c9a-49b7-a7be-ce3349decd32 v2, score 48.2, dist 4.9 m,
area 278.9 m2, Overture height 5.181818008422852, name 'Claymont Stone School',
evidence ['dist 4.9m', "name-sim 0.52 'Claymont Stone School'"]. NRHP point [-75.45475374399996, 39.80462721600003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.45472942, 39.804793870000005), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.3 m, total 9.5 m. Eave 4.3/ridge 7.1m one-story high-ceiling school from ph03; NE chimney 9.5 total. Overture height 5.18m between eave/ridge, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Pyramidal rear roof approximated by pyramid cap overlapping twin gables; datestone/plaque as discs, lettering not modelled; rear addition split simplified.

## Judge reviews

# Judge — 90001715 (separate critical judge NJ32, did not sculpt)

Final scores: 3.0/4.5/3.0/4.0/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Pyramid rear cap over twin gables makes a bulky double-peaked roof, and datestone/plaque discs are oversized clock-like features.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity confident: Overture 'Claymont Stone School' is the same building, footprint rectangle plus rear strip matches double wing and rear additions. Each facade door plus two sash and eight side sash per side are exact; recessed SW facade with three-post porch is modelled. Palette dark granite stone, dark asphalt roof and pale German-siding rear additions is right (render tan is renderer default). Chimney is very tall/thin and stone/brick split and shingled porch gable are not distinguished.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
