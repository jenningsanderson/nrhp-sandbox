---
nrhp_ref: 71000050
name: Bartlett, Josiah, House
state: new-hampshire
county: rockingham
city: Kingston
address: Main St.
gers_id: fdbd2272-cebb-417c-a0f4-e8378c72aa92
overture_version: 4
status: held
lon: -71.055228875
lat: 42.935787275
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000050
sculpt: sculpt.py
anchor:
  lon: -71.055228875
  lat: 42.935787275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af754e5887c351c05d370076c9774540d84ae82e89c351c09e680d94ca7745402ad0dd648ac351c0298cd24ac6774540cc5aaf8e88c351c07d1a9c2dc5774540af754e5887c351c05d370076c9774540
  bbox:
  - -71.0553219
  - 42.9357049
  - -71.0551358
  - 42.9358697
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-2): assumptive fragment main-block
  footprint 152.9m2 matching 49x35ft house, wing/barn/porch modelled beyond footprint;
  rematch to merged complex (JUDGE, mean 3.20 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-2): assumptive fragment
    main-block footprint 152.9m2 matching 49x35ft house, wing/barn/porch modelled
    beyond footprint; rematch to merged complex (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000050 — Bartlett, Josiah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1774 Josiah Bartlett, 2.5-story frame clapboard 49x35ft 5x2 bays, 2 interior chimneys ridge gable, 6/6 sash louvered blinds, early-19th 2-story wing 20x39ft southwest rear + 1-story porch south (outside chosen main footprint, flagged), Greek Revival giant corner pilasters, cornices first-floor front/side, entrance pilasters/cornice center east, square porch columns, attached barn rear wing. Photos viewed east/south: white 5-bay gable, chimneys, wing/barn left rear.

## Match decision

assumptive identity_held: REJECTED top f89b1804 421.7m2 score74.2 dist12.5 - oversize merged/east complex crossing toward Main St, not 49x35ft house; chosen fdbd2272 152.9m2 score52.5 dist17.5 rectangle 15.3x9.9m matching 49x35ft main block west of Main St; wing/barn not in footprint. Chosen GERS `fdbd2272-cebb-417c-a0f4-e8378c72aa92` v4, score 52.5, dist 17.5 m,
area 152.9 m². Anchor = footprint ring vertex-mean (-71.0552289, 42.9357873),
never the NRHP point (-71.05503764190665, 42.9356084515631).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 68°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: documented complex added at nomination size beyond main-block footprint - 20x39 ft 2-story SW wing, attached rear barn with rear doors, 1-story south porch on square columns; chimneys brick-toned (green blinds no longer misapplied), windows dark. Footprint fit remains capped (fragment footprint; wing/barn outside it) - honest geometry, identity still held.

Heights eave 6.4 m / total 9.6 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 71000050 Bartlett, Josiah, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 2/4/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Add the documented 2-story southwest wing, south porch and rear barn, or rematch to the merged complex footprint
footprintProblem: fragment
Main block alone is accurate: 15.2x9.8 m vs text 49x35 ft, 5x2 bays, ridge gable, two interior chimneys.
But the nomination/photo building includes a 20x39 ft 2-story wing, 1-story porch and attached barn, all absent, so massing is a fragment.
Greek Revival corner pilasters and window/door cornices are present as slabs; porch square columns are missing with the porch.
White clapboard and dark roof are right; accent-green chimneys should be brick (green belongs to the louvered blinds).
Assumptive match is justified by size against the rejected 421.7 m2 merged candidate, but footprint fit stays capped until the complex is modeled.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Wing/barn/porch are modelled beyond the fragment main-block footprint; rematch to merged complex or accept capped footprint fit.
footprintProblem: fragment
Improvement vs prior 3.00: documented 20x39 ft SW wing, rear barn and south porch on square columns are added at nomination size; chimneys are brick and green is no longer misapplied.
No regression vs stage 3; wing window rhythm is regular. Green louvered blinds remain undifferentiated and identity/footprint cap keeps it held.
