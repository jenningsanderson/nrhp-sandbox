---
nrhp_ref: '94001605'
name: Elder--Moffitt House
state: arizona
county: maricopa
city: Phoenix
address: 1336 W. Taylor St.
gers_id: ae5e94d9-f9c1-476f-b49f-bf33f129a55b
overture_version: 2
status: finished
held_reason: null
lon: -112.0898099
lat: 33.4599315
eave_height_m: 3.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001605
sculpt: sculpt.py
anchor:
  lon: -112.0898099
  lat: 33.4599315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000104c2487be055cc0895e46b1dcba4040104c2487be055cc0ec87d860e1ba4040a461e75cc0055cc0ec87d860e1ba4040a461e75cc0055cc0895e46b1dcba4040104c2487be055cc0895e46b1dcba4040
  bbox:
  - -112.0898659
  - 33.45986
  - -112.0897539
  - 33.460003
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001605 — Elder--Moffitt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1894 Queen Anne Cottage/Mass Vernacular, L-shaped 1-story wood frame 25x25ft, hip roof intersected by gable over offset facade ell, asphalt shingles, clapboard, stone foundation, recessed entry veranda wood posts, 1/1 double-hung windows, two off-center glazed panel entries, boxed cornice, jig-cut porch brackets, diamond shingles at gable head, chimney in photo.

## Match decision

Chosen GERS `ae5e94d9-f9c1-476f-b49f-bf33f129a55b` v2, score 90.0, dist 0.0 m,
area 164.4 m². footprint 164m2 includes west addition; modelled documented 25x25ft L house + front gable ell within footprint
Anchor = footprint ring vertex-mean (-112.08980990, 33.45993150), never the NRHP point
(-112.08977509599998, 33.45993368000006). Model centre offset (-0.35, -0.13) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 7.6×7.6 m main range (u at 180°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.88, 0.85, 0.76, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=3, texture_from_stage=3, wall_color_from_stage=3)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.5 m / total 6.3 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 94001605 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Openings denser and more X-irregular than documented 1/1 sash; jig-cut brackets/diamond shingles not legible
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
L-shaped hip roof intersected by front gable ell, recessed veranda, chimney and clapboard/asphalt palette match photo well; score-90 point-in footprint. Footprint 164m2 includes west addition, hence complex, but documented 25x25ft house modelled within it. Two off-center entries generic.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.
