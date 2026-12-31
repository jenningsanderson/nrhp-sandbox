---
nrhp_ref: '79002026'
name: Dorroh-Trent House
state: oklahoma
county: roger_mills
city: Hammon
address: 11th and Conley Sts.
gers_id: 1909bec5-9700-4571-a189-32c1d6811b89
overture_version: 4
status: finished
held_reason: null
lon: -99.37725645
lat: 35.63517125
eave_height_m: 5.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002026
sculpt: sculpt.py
anchor:
  lon: -99.37725645
  lat: 35.63517125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009472adac23d858c0c0e72c584fd1414075502e3226d858c0ef99db734fd14140ab07cc4326d858c04534153d4bd14140ca294bbe23d858c0158266214bd141409472adac23d858c0c0e72c584fd14140
  bbox:
  - -99.3773355
  - 35.6351053
  - -99.3771774
  - 35.6352372
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 79002026 — Dorroh-Trent House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 two-story eight-room wood-frame house, milled clapboard painted white, Tuscan-order unfluted porch columns, compound crossed-gable roof asphalt shingles, sash windows with two large lights, bay window with three sash windows on east side, attached garage NW, north stoop addition; diamond window east replaced by double-hung sash. Photos 1-2 viewed (1979 and c.1910, wraparound porch, steep front gable + cross gable).

## Match decision

Chosen GERS `1909bec5-9700-4571-a189-32c1d6811b89` v4, score 90.0, dist 0.0 m,
area 198.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 80.3; 14.4x14.1m near-square footprint includes house+porch.
Anchor = footprint ring vertex-mean (-99.37725645, 35.63517125), never the NRHP point
(-99.37726799499995, 35.635212340000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 87.7°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 5.7 m / total 9.2 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.88, 0.86, 0.8],
roof [0.38, 0.36, 0.34], accent [0.25, 0.3, 0.36], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 79002026 Dorroh-Trent House

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: wraparound porch roof is segmented/heavy and the east three-sash bay window and attached NW garage are weak, though the crossed-gable house reads clearly
footprintProblem: none

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-79002026.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Steep compound crossed gables, two-story white clapboard massing, Tuscan porch columns, regular sash openings and exact near-square footprint match the 1979/c.1910 photos well. Porch deck/steps are plain and some windows are partially obscured by the porch roof. Regression/detail: window rhythm is regular, chimney is subordinate, no spurious dormers/signage; future work should only refine bay window/garage without complicating the silhouette.
