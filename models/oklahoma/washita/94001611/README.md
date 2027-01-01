---
nrhp_ref: '94001611'
name: Canute Service Station
state: oklahoma
county: washita
city: Canute
address: Jct. of Main St. and US 66, SW corner
gers_id: f7445301-3da8-49ae-ae6b-d9f40193a227
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.2807154
lat: 35.42168615
eave_height_m: 4.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001611.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001611.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001611
sculpt: sculpt.py
anchor:
  lon: -99.2807154
  lat: 35.42168615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b2e0d979f6d158c0a4cd27e1f8b54140be07f9eaf4d158c0398dfee1f8b54140be07f9eaf4d158c06da8bd2dfdb5414015cb8866f9d158c06da8bd2dfdb5414015cb8866f9d158c0b84489f1f5b5414045c88a2bf8d158c0b84489f1f5b5414045c88a2bf8d158c0d35ff93dfbb54140b2e0d979f6d158c0681fd03efbb54140b2e0d979f6d158c0a4cd27e1f8b54140
  bbox:
  - -99.2808472
  - 35.4215681
  - -99.2805736
  - 35.4217889
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001611 — Canute Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): triangular pediments with tile coping + castellations along front and canopy, tiled diamonds, storefront/garage/doors as proud panels on re-entrant front, false-front door/display windows, red-tile west gable; addressing judge largest discrepancy (missing Pueblo Deco parapets/castellations/diamonds, blank elevations). Complex L footprint unchanged.
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Pueblo Deco service station, three asymmetrical bays: east canopied bay + center bay crowned by pair of triangular parapets (service station), west long gabled roadhouse/dance-hall section with stucco false front; stucco walls, continuous belt course, castellations alternating triangular pediments with tile coping at corners/canopy, tiled diamonds, red clay roof tiles; east elevation garage door + oversized door; center paired aluminium/glass windows + paneled door; false-front centered door flanked display windows, transom covered; gabled tin roof behind false front; recent metal addition SW. Photos 1-2 viewed.

## Match decision

Chosen GERS `f7445301-3da8-49ae-ae6b-d9f40193a227` v4, score 90.0, dist 0.0 m,
area 352.6 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, margin 61.6; 24.8x24.4m L footprint = north building band + east canopy leg + west gabled leg, modelled in those parts.
Anchor = footprint ring vertex-mean (-99.28071540, 35.42168615), never the NRHP point
(-99.28059461599997, 35.421688009000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 4.3 m / total 5.6 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.84, 0.78, 0.68],
roof [0.55, 0.3, 0.22], accent [0.25, 0.22, 0.2], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 94001611 Canute Service Station

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Pueblo Deco identity is missing: triangular parapets, castellations, tile coping and tiled diamonds do not read, and the false-front/canopy elevations are mostly blank
footprintProblem: complex

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-94001611.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

L-shaped canopy-plus-building massing, stucco palette and red tile accents are recognizable, and the canopy on posts is the right feature. The west gabled roadhouse section reads as a dark flat-roofed box, garage/display/paired windows and doors are sparse or distorted, and the metal addition is folded into the complex footprint. Regression/detail: add only documented parapet/castellation rhythm and regular storefront openings; no invented signage.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Pueblo Deco false-front/canopy elevations still sparse: triangular parapets/castellations present but tiled diamonds, display/garage openings weak on complex L footprint
footprintProblem: complex
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Canopy on posts, castellations and west gabled section improved. Regression vs stage-3: only documented parapet rhythm added, storefront openings regular, no invented signage.
