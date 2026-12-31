---
nrhp_ref: '89001966'
name: Cordell Carnegie Public Library
state: oklahoma
county: washita
city: Cordell
address: 105 E. First St.
gers_id: 237c8ba9-9778-402c-98b6-05a2d6bf85a6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.9897197
lat: 35.2925913
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001966
sculpt: sculpt.py
anchor:
  lon: -98.9897197
  lat: 35.2925913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000051195af855bf58c0f45fd67a75a5414085db903559bf58c0596dfe5f75a541402cc13d2a59bf58c025389ac871a54140f8fe06ed55bf58c0c02a72e371a5414051195af855bf58c0f45fd67a75a54140
  bbox:
  - -98.9898199
  - 35.2925349
  - -98.9896195
  - 35.2926477
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001966 — Cordell Carnegie Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): curvilinear Mission parapets as stepped scroll tiers with medallions, symmetrical arched stained-glass facade (compound entry, flanking + outer arches), regular side arches (none oversized), reduced roof overhang, parapet-integrated chimneys; addressing judge largest discrepancy (rectangular parapet slabs, sparse facade).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911 red-brick one-story Mission/Spanish Colonial Revival Carnegie library (now Washita County Museum), decorative brickwork, cast-concrete ornament, stained-glass arched windows, curvilinear mission parapets on east/west walls rising almost to ridge with external-wall chimneys and scrolled iron tie-rod ends, low hipped roof wide overhang exposed rafters (red tile replaced by composition shingles 1950s), first floor raised half-story over basement, symmetrical facade, pilaster-accented entrance, compound arches, white bands. Photos 1-2 viewed (front facing north camera, west elevation).

## Match decision

Chosen GERS `237c8ba9-9778-402c-98b6-05a2d6bf85a6` v2, score 90.0, dist 0.0 m,
area 217.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 67.2; Overture name 'Washita County Museum' confirms identity (library's current use); 18.0x12.1m rectangle.
Anchor = footprint ring vertex-mean (-98.98971970, 35.29259130), never the NRHP point
(-98.98968772599994, 35.292619081000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 1.1°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 5.4 m / total 8.6 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.5, 0.26, 0.2],
roof [0.32, 0.3, 0.3], accent [0.85, 0.82, 0.74], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 89001966 Cordell Carnegie Public Library

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: curvilinear Mission parapets render as plain rectangular slabs and the symmetrical arched stained-glass facade is too sparse, with one oversized arch dominating the side
footprintProblem: none

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-89001966.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Raised one-story block, exact footprint, low hipped roof, entrance stairs, white banding and red-brick palette (washed tan in render) are close. Wide roof overhang reads as a heavy dark slab, exposed rafters/cast-concrete ornament/compound arches are weak, and external chimneys are boxy slabs. Regression/detail: regularize arched windows to the documented symmetrical rhythm, shape parapet curves/scrolls, and keep tie-rod/chimney details subordinate.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Mission parapets now read as stepped slabs rather than curvilinear parapets with scrolls; roof overhang still a heavy dark slab
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Symmetrical arched stained-glass facade regularized, stairs/banding present. Regression vs stage-3: parapet stepping is over-complication vs documented curve; chimneys/tie-rods subordinate, no invented openings.
