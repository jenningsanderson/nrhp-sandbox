---
nrhp_ref: '95000746'
name: Housing Storage Supply Warehouse
state: arizona
county: maricopa
city: Mesa
address: Jct. of 11th and A Sts., NW corner, Williams AFB
gers_id: c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5
overture_version: 1
status: finished
held_reason: null
lon: -111.68117475
lat: 33.3040173
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000746
sculpt: sculpt.py
anchor:
  lon: -111.68117475
  lat: 33.3040173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000192ce63194eb5bc03f75070ceda6404068db7a979ceb5bc075d080d5eca640401be20e8a9ceb5bc0d175e107e7a64040cc327a2494eb5bc09c1a683ee7a64040192ce63194eb5bc03f75070ceda64040
  bbox:
  - -111.6814326
  - 33.3039255
  - -111.6809169
  - 33.3041091
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 95000746 — Housing Storage Supply Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1941 Housing Storage Supply Warehouse S-726, rectangular 1-story wood frame 150x60ft, raised floor concrete foundation/piers, gable rolled-asphalt roof, wood shiplap (T1-11 south), eight sliding loading-dock doors (four wood batten north, four metal south with wood docks), 6/6 wood windows.

## Match decision

Chosen GERS `c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5` v1, score 90.0, dist 0.0 m,
area 933.7 m². Defensible match by score/point/name convergence.
Anchor = footprint ring vertex-mean (-111.68117475, 33.30401730), never the NRHP point
(-111.68105483799997, 33.30401864100003). Model centre offset (0.79, 0.08) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 45.7×18.3 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.76, 0.7, 0.58, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=3, texture_from_stage=3, wall_color_from_stage=3)`),
ROOF [0.36, 0.34, 0.32, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.4 m / total 7.6 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95000746 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Sliding loading-dock doors/docks small and not clearly eight (four wood batten north, four metal south)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Long 150x60ft rectangular wood shiplap warehouse, gable rolled-asphalt roof and raised dock rhythm match photo/Section 7; score-90 point-in, 934m2 footprint close to documented area. 6/6 windows generic X panels but bay rhythm regular enough. No invented dormers/chimneys/signage.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.
