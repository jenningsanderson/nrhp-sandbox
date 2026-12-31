---
nrhp_ref: '87002481'
name: Volunteer Lookout Cabin
state: arizona
county: coconino
city: Bellemont
address: Kaibab National Forest
gers_id: a9dfa453-1190-4e6f-ac5f-6d787a3655a6
overture_version: 4
status: held
held_reason: 'identity_held: assumptive nearest, score<34'
lon: -111.89559075
lat: 35.218037
eave_height_m: 2.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002481
sculpt: sculpt.py
anchor:
  lon: -111.89559075
  lat: 35.218037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005a4a969350f95bc0a1bdfa78e89b414083ddb06d51f95bc0710514eae99b41406b813d2652f95bc0c493ddcce89b41405930f14751f95bc0f54bc45be79b41405a4a969350f95bc0a1bdfa78e89b4140
  bbox:
  - -111.895639
  - 35.217998
  - -111.895543
  - 35.218076
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: assumptive nearest, score<34'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002481 — Volunteer Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (photos-only, text not digitized)

Text not digitized; Photos PDF viewed: 1-story horizontal-siding lookout cabin, steep gable roof light shingles/metal, brick chimney at ridge end, two multi-pane sash windows in long side, plain trim.

## Match decision

Chosen GERS `a9dfa453-1190-4e6f-ac5f-6d787a3655a6` v4, score 32.8, dist 7.2 m,
area 37.2 m², sources Microsoft ML Buildings, candidate name None.
Nearest 37.2 m2 at 7.2 m score 32.8, margin 11.5 over 26.1 m2 neighbour; cabin size convergence.
Identity: identity_held: assumptive nearest, score<34.
Anchor = footprint ring vertex-mean (-111.89559075, 35.21803700), never the NRHP point
(-111.89554179999999, 35.21794429500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -45.26°,
   u -3.5..3.4 m, v -2.7..2.8 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.

Palette wall [0.36, 0.28, 0.2, 1] / roof [0.72, 0.7, 0.66, 1] / accent [0.22, 0.18, 0.14, 1], texture clapboard —
from evidence materials, not generic tan. Heights eave 2.6 m / total
4.4 m. Eave 2.6/total 4.4 m from window/door proportion in photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 87002481 Volunteer Lookout Cabin

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: assumptive identity (score 32.8, 7.2 m) and inferred gable-end door; brick chimney sits too centrally on the ridge
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Photos-only: 1-story horizontal-siding lookout cabin, steep gable roof in light shingles/metal, brick chimney near a ridge end, two multi-pane sash windows in the long side, plain trim. Model matches steep roof, dark siding/light roof palette, two-window long elevation and chimney; end window is documented in the second photo. Door position is inferred and unseen elevations follow the same rhythm.

Regression/detail: windows regular and paired as photographed; chimney present, no dormers/signage invented. Identity cap keeps footprint at 3 despite good size convergence.
