---
nrhp_ref: '78000592'
name: Memphis, Paris, and Gulf Depot
state: arkansas
county: howard
city: Mineral Springs
address: AR 27
gers_id: 9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.9113176
lat: 33.87580587
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000592
sculpt: sculpt.py
anchor:
  lon: -93.9113176
  lat: 33.87580587
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f34707da537a57c009ea4aba1cf040404c625ae5537a57c059f55e2118f0404083da1434527a57c0ca3a771618f0404029c0c128527a57c0e56f8cae1cf04040f34707da537a57c009ea4aba1cf04040
  bbox:
  - -93.9113706
  - 33.8757351
  - -93.9112646
  - 33.8758767
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000592 — Memphis, Paris, and Gulf Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1908 single-story rectangular wood-frame depot; vertical board-and-batten lower half, weatherboard above, gabled roof, brick foundation; east (track) elevation projecting telegrapher's bay + double-wide loading door; west entrance, loading platform, double-wide door; arched louvered attic vents; 9/1 windows. Section 7 read; B&W photo pages in Text PDF viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a` v4, score 32.6, dist 7.4 m,
area 148.1 m², sources Microsoft ML Buildings.
score 32.6, dist 7.4 m, area 148.1 m2, margin 11.7 over 357.9 m2 L-shaped neighbour to south (rejected: too large/merged for modest depot); nearest <=25 m on AR 27, assumptive identity_held.
Anchor = footprint ring vertex-mean (-93.91131760, 33.87580587), never the NRHP point
(-93.91129926899998, 33.87566811500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×15.5 m frame (u at -0.9°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 3.6 m / total 5.6 m from nomination form and photo
proportion. Palette wall [0.78, 0.72, 0.62, 1], roof [0.45, 0.42, 0.4, 1], accent [0.3, 0.28, 0.25, 1], texture clapboard.
Gaps/inference: Identity assumptive (nearest-footprint rule); exact bay/door positions inferred from text+photo; colour inferred (B&W photos). Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 78000592 Memphis, Paris, and Gulf Depot

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: identity is assumptive nearest-footprint and the board-and-batten/weatherboard split is only a thin band; telegraph bay is a boxy projection
footprintProblem: none

Identity: identity_held: nearest 7.4 m on AR 27, L-shaped neighbour rejected, 9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a.

Critique: Rectangular wood-frame depot, gabled roof, east telegrapher's bay, double-wide loading doors east/west, west entrance/platform, arched attic vents and brick foundation band match Section 7/B&W photos. Colour inferred from B&W. Regression/detail: openings sparse and regular, no invented chimney/dormer/signage.
