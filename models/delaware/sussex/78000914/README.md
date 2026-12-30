---
nrhp_ref: '78000914'
name: Melson House
state: delaware
county: sussex
city: Atlanta
address: N of Atlanta on SR 30
gers_id: 3d4559d9-c60f-4836-979b-00511ab4d27b
overture_version: 4
status: held
lon: -75.68173626666666
lat: 38.72391001111111
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000914.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000914.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000914
anchor:
  lon: -75.68173626666666
  lat: 38.72391001111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000129ac9dca1eb52c02d0ec237a85c43409578e51fa2eb52c0c25d0718a75c4340a8453305a1eb52c022aef776a65c4340376277cb9feb52c0319177b3ab5c43404221020ea1eb52c01935046cac5c4340ad4786c1a1eb52c08cb49e6ba95c43400cf1fe2ea2eb52c09115b2a9a95c4340c56faf71a2eb52c0e5a37b8ca85c4340129ac9dca1eb52c02d0ec237a85c4340
  bbox:
  - -75.6817898
  - 38.7238301
  - -75.6816281
  - 38.7240119
publishable: false
held_reason: 'identity assumptive: rival eastern candidate close (35.9 vs 37.6), shape-convergent
  but unproven'
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity assumptive: rival eastern candidate close (35.9 vs 37.6),
    shape-convergent but unproven'
  sculptor_agent: 5923ecf2-f79a-4fa2-aba0-1371ed8d0b4f
  judge_agent: 3b75c547-7373-4b4e-a871-49ad33bd945d
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000914 — Melson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Evidence: NPS Text Section 7 + Photos pp.1-10 viewed (SW/south gable pp.1,3, west front p.5, east rear p.7, frame wing p.9). 18th-c. farmhouse facing west to Rd.30: main two-story brick section three bays wide, frame porch over most of first-floor front, belt course + water table all sides, Flemish bond once whitewashed, exterior end chimneys both ends, 2-over-2 Victorian sash in original reveals, flat arches over first-floor windows; to the north two one-story wings on axis (brick, then frame with beaded clapboard), brick wing extended east early, dormers front and rear on both wings. Outbuildings east not included.
MATCH: top candidate 3d4559d9 (score 37.6, dist 2.4 m, 139 m2) chosen over 67045695 (35.9, 4.1 m, 164 m2) east of it, read as the excluded eastern outbuilding range; chosen footprint at frame angle 70 deg reads exactly as main block + narrower offset wings. Identity assumptive (no name/address evidence, ML footprint). Anchor unverified.

Identity confidence: assumptive — nearest footprint, shape reads as main+wings; eastern candidate read as excluded outbuildings. Chosen GERS 3d4559d9-c60f-4836-979b-00511ab4d27b v4,
score 37.6, dist 2.4 m, area 139.4 m2,
Overture height 3.0960278511047363, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 2.4m']. NRHP point [-75.68160329899996, 38.72399984000003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.68173626666666, 38.72391001111111), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.8 m. Main eave 5.6/ridge 8.0 m, end chimneys 8.8 m from Photos pp.1,3,5 proportions (two-story brick block); wings eave 2.9/ridge 4.6 m. Overture height 3.10 m is a wing-scale value, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 78000914 Melson House (independent, did not sculpt)

Final scores: 4/3.5/3/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Eight large gabled wing dormers (front+rear, both wings) overstate the small dormers in Photos pp.5,9 — shrink/shed-roof them; identity remains assumptive and should be verified against the eastern candidate.
footprintProblem: unsure-match

Identity: assumptive but shape-convergent — no name/address evidence and rival candidate 67045695 scored close (35.9 vs 37.6), yet chosen footprint's main-block + porch offset + narrower on-axis wings matches Section 7 exactly; eastern candidate plausibly the excluded outbuildings. Not proven.
Massing/roof 4: two-story three-bay main block, front porch, two one-story on-axis wings (brick then frame) with gable roofs match text and Photos pp.1,5,9.
Openings/bays 3.5: regular three-bay front/rear sash rhythm, centre doors, wing windows/door plausible; rear and wing bay counts partly inferred.
Features 3: exterior end chimneys with stepped shoulders, belt course, water table, porch posts/rail and flat arches present; dormers too large/numerous-looking and chimney caps boxy.
Materials/color 3.5: pale whitewashed-brick wall, darker roof, pale frame wing fit "once whitewashed" Flemish bond + beaded clapboard (render ignores wall texture).
Footprint fit 3.5: model extents match footprint in frame (main u-7.3..0.7 v-5.7..3.8 incl. porch; wings u0.7..11.5 v-5.8..1.3); plinth slab overshoots slightly; capped for unsure identity/anchor.
