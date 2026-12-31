---
nrhp_ref: '86002630'
name: Littlefield, Inez and Davis, Bea, House
state: arizona
county: pinal
city: Florence
address: 1913 Elizabeth St.
gers_id: dee6b67a-3f5c-4023-ab9b-e7754b6bf7a8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3861368
lat: 33.0273254
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002630
sculpt: sculpt.py
anchor:
  lon: -111.3861368
  lat: 33.0273254
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009c4aabc6b7d85bc03c4f97207e834040623bce23b5d85bc0374aa82a7e834040b5392927b5d85bc0fac962ac80834040baa871cab7d85bc06b0f7ba1808340409c4aabc6b7d85bc03c4f97207e834040
  bbox:
  - -111.3862177
  - 33.0272866
  - -111.3860559
  - 33.0273643
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002630 — Littlefield, Inez and Davis, Bea, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1924 Bungalow, inventory form in Photos PDF (Text not digitized): 1 story, 30x20 ft, local cobblestone construction (only wholly cobblestone house in Florence), gable roof asbestos shingle, exposed rafters, 6-part wood casements, central glazed entry, rubble veranda, rubble cobblestone foundation. Photo: front cross-gable, cobblestone walls and chimney, inset rubble porch.

## Match decision

Chosen GERS `dee6b67a-3f5c-4023-ab9b-e7754b6bf7a8` v4, score 35.4, dist 4.6 m,
area 127 m², sources Microsoft ML Buildings, margin 4.6 over next
candidate (score 30.8, 57 m²).
awaiting judge; footprint 127m2 vs 30x20ft (56m2) inventory block - includes veranda/additions or ML overreach, footprintProblem likely too-big. Anchor = footprint ring vertex-mean (-111.3861368, 33.0273254), never the NRHP point
(-111.38626573999994, 33.02728767000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 0.5°,
   modelled extent 15.0×8.4 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.55, 0.48, 0.42, 1] / roof [0.38, 0.3, 0.24, 1] / accent [0.35, 0.3, 0.26, 1], texture stone,
from the documented materials above (not generic tan). Heights eave 3.2 m /
total 5.6 m from nomination form, photo proportion and Overture height
3.7656431198120117. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank 127 m2 outline to documented 30x20 ft cobblestone block + front cross-gable bay with gable window, rubble-pier porch, darker cobblestone palette, dense casements. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002630 Littlefield, Inez and Davis, Bea, House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: compact 30x20 ft cobblestone bungalow stretched to a 15.0x8.4 m long block (127 m2 vs 56 m2); front cross-gable/dormer and cobblestone identity lost
footprintProblem: too-big

## Critique
Gable roof, chimney and inset rubble porch are attempted, but photo's front-facing cross-gable with small dormer windows and stone chimney at the gable end is not reproduced, walls render plain tan (cobblestone texture not legible in render, palette mid-brown), and 6-part casements/central glazed entry are sparse. Margin over next candidate only 4.6.

## Regression / detail check
Windows sparse/irregular in render; silhouette long gable vs compact cross-gable, chimney present but misplaced relative to photo, no signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 127 m2 footprint vs 30x20 ft (56 m2) cobblestone block caps fit; front cross-gable window is mangled and chimney oversized, cobblestone identity not legible
footprintProblem: too-big

### Critique
Compact stage-5 block, front cross-gable, rubble-pier porch, denser casements and darker cobblestone/stone palette (renderer texture-blind) improve on the stretched stage-3 long block. Central glazed entry and 6-part casements still bowtie/small in render.

### Regression / detail check
Regression/detail: cross-gable/porch/chimney retained and enlarged with evidence, openings more regular. Oversized chimney and X-mangled gable window are detail defects; no black bands/detached dormer.
