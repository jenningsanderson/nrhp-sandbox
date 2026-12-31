---
nrhp_ref: '93000519'
name: Big Springs Ranger Station
state: arizona
county: coconino
city: Big Springs
address: Along Ryan Rd., Kaibab NF
gers_id: 543df1c6-4ea0-4328-a2bd-2d76e2896f74
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.35038365
lat: 36.6034103
eave_height_m: 3.1
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000519
sculpt: sculpt.py
anchor:
  lon: -112.35038365
  lat: 36.6034103
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075012f336c165cc063ee5a423e4d42402dd967846d165cc0c99f5edf3d4d424057e5e72b6d165cc06ba395d63a4d42409f0dafda6b165cc005f291393b4d424075012f336c165cc063ee5a423e4d4240
  bbox:
  - -112.3504344
  - 36.6033581
  - -112.3503329
  - 36.6034625
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000519 — Big Springs Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Big Springs Ranger Station historic core 1934: dwelling (A-1N bungalow, low cross-gable asphalt shingles, exposed purlins/rafters wide eaves, open two-bay porch square posts, narrow clapboard, external stone chimney flanked by 6-light casements, 6/1-4/1 sash), office (B-2, cross-gabled two-bay porch, two doors), barn/garage board-and-batten. Photo shows dwelling+office pair.

## Match decision

Chosen GERS `543df1c6-4ea0-4328-a2bd-2d76e2896f74` v4, score 35.9, dist 4.1 m,
area 76.0 m², sources Microsoft ML Buildings, candidate name None.
Score 35.9 dist 4.1 m area 76.0 m2; second core building 142.2 m2 at 11.6 m. Modelled as dwelling-type cross-gable bungalow; which core building this footprint is cannot be proven from candidate data.
Identity: identity_held: which of 3 contributing core buildings uncertain.
Anchor = footprint ring vertex-mean (-112.35038365, 36.60341030), never the NRHP point
(-112.35045881999997, 36.60335515100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -79.56°,
   u -5.2..5.2 m, v -3.7..3.7 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): dwelling-type form improved honestly: porch cross-gable shrunk/lowered, unevidenced porch rail removed, square porch posts, casements flanking external chimney, rafter brackets both eaves, foundation band; identity cap unchanged.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.62, 0.58, 0.5, 1] / roof [0.32, 0.3, 0.28, 1] / accent [0.3, 0.24, 0.18, 1], texture clapboard —
from evidence materials, not generic tan. Heights eave 3.1 m / total
5.3 m. Eave 3.1/total 5.3 m bungalow form + photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 93000519 Big Springs Ranger Station

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: which of the three contributing core buildings this 76.0 m2 footprint is cannot be proven, so the dwelling-type model may be the office or another core building
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photo: 1934 core of dwelling (low cross-gable, wide eaves, exposed purlins/rafters, open two-bay porch on square posts, narrow clapboard, external stone chimney, 6/1-4/1 sash), office with cross-gabled two-bay porch and two doors, and board-and-batten barn/garage; photo shows office + dwelling pair. Model is a credible cross-gable bungalow with porch, posts, brackets and external chimney, but the porch cross-gable roof is oversized, porch rail is not clearly evidenced, and identity uncertainty caps the verdict.

Regression/detail: openings regular, chimney/porch silhouette plausible; no signage/dormers invented. Identity cap applied.

## Re-judge after stage-5 fix - 93000519

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: which of the three contributing core buildings this 76.0 m2 footprint is cannot be proven, so the dwelling-type model may be the office or another core building
footprintProblem: complex

Stage-5 shrinks/lowers the porch cross-gable, removes the unevidenced porch rail, and keeps square porch posts, external stone chimney with flanking casements, rafter brackets on both eaves, foundation band and narrow-clapboard palette, matching the Section 7 dwelling description and the office/dwelling photo pair better than stage-3. As a dwelling-type model the form is now credible.

Regression/detail: openings regular vs stage-3, complexity reduced rather than added; chimney/porch silhouette plausible, no signage/dormers invented. Identity cap unchanged: footprint fit below 3, so HELD despite mean at the bar.
