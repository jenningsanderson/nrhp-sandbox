---
nrhp_ref: '86002629'
name: Huffman, Dr. George, House
state: arizona
county: pinal
city: Florence
address: 507 E. Butte St.
gers_id: 5a124253-9a6f-48b9-a01b-82d377098106
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3828475
lat: 33.0309227
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002629
sculpt: sculpt.py
anchor:
  lon: -111.3828475
  lat: 33.0309227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fba188fb7ed85bc0dfdfa0bdfa834040235ae14c82d85bc03e16ecd0fa834040c351a85d82d85bc0014576eff28340405371885d80d85bc0ddcab7e3f2834040b290ca5e80d85bc00d69f926f2834040fbb8910d7fd85bc0d2ac6c1ff2834040fba188fb7ed85bc0dfdfa0bdfa834040
  bbox:
  - -111.3829569
  - 33.0308265
  - -111.3827504
  - 33.0310918
publishable: false
footprint_problem: merged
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

# 86002629 — Huffman, Dr. George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1919 Craftsman Bungalow, inventory form in Photos PDF (Text not digitized): 1.5 story, 50x40 ft, adobe with stucco, gable roof asbestos shingles, exposed rafters, wood casements, central glazed entry, veranda with cobblestone base and four cobblestone piers, stone foundation; wide stairs to second floor. Photo: broad low roof, wide front dormer, full veranda on cobblestone piers.

## Match decision

Chosen GERS `5a124253-9a6f-48b9-a01b-82d377098106` v4, score 39.5, dist 0.5 m,
area 521 m², sources Microsoft ML Buildings, margin 15.5 over next
candidate (score 24.0, 43 m²).
awaiting judge; footprint 521m2 far exceeds 50x40ft (186m2) - merged ML footprint (clinic/garage/additions); stage-5 modelled at documented size centred on anchor, footprintProblem likely merged/too-big. Anchor = footprint ring vertex-mean (-111.3828475, 33.0309227), never the NRHP point
(-111.38274779199998, 33.030906637000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.2°,
   modelled extent 29.1×18.9 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.86, 0.78, 0.64, 1] / roof [0.45, 0.42, 0.4, 1] / accent [0.48, 0.42, 0.36, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.4 m /
total 6.0 m from nomination form, photo proportion and Overture height
4.679610252380371. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank merged 521 m2 outline to documented 50x40 ft bungalow, wide grouped-casement dormer, cobblestone-pier veranda, dense regular casements. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002629 Huffman, Dr. George, House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/1 = 2.00
Verdict: HELD
Largest discrepancy: 521 m2 merged footprint (clinic/garage/additions) modelled whole vs 50x40 ft (186 m2) house; broad roof slab swallows the 1.5-story bungalow
footprintProblem: merged

## Critique
Photo shows a broad low Craftsman roof, wide front dormer with grouped casements, and full veranda on four cobblestone piers. Render dormer is small/offset, veranda piers/base do not read as cobblestone, openings sparse, and the 29.1x18.9 m extent is not the house. Stucco/asbestos-shingle palette is plausible. Identity at point is strong (0.5 m) but footprint is merged.

## Regression / detail check
Grouped dormer windows present in code but underscaled; silhouette roof-dominated, chimney/dormer placement weak, no signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 521 m2 merged footprint (clinic/garage/additions) vs 50x40 ft (186 m2) house caps fit; broad roof still dominates and cobblestone veranda piers/base do not read as cobblestone
footprintProblem: merged

### Critique
Stage-5 documented-size bungalow with wide grouped-casement dormer, full veranda and denser casements is much closer to photo; stucco/asbestos-shingle palette plausible. Exposed rafters and cobblestone identity remain token, roof reads hip-like rather than broad gable.

### Regression / detail check
Regression/detail: dormer enlarged and openings regularised vs stage-3, no evidenced deletion. Chimney/veranda detail underscaled, dormer not mangled, no black bands; unevidenced complexity not added.
