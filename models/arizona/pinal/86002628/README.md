---
nrhp_ref: '86002628'
name: Henry, C. D., House
state: arizona
county: pinal
city: Florence
address: 1520 Willow St.
gers_id: 15410c2d-55c8-46aa-a690-2c21e4eaf5fb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3896507
lat: 33.0304044
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002628
sculpt: sculpt.py
anchor:
  lon: -111.3896507
  lat: 33.0304044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a3be767aefd85bc033d879c0e1834040387e4d7befd85bc07a562d44e2834040aa0eb919eed85bc02153e34ae283404086ab0320eed85bc0ba4db857e6834040df7a0382efd85bc0a810d951e68340403e9a4583efd85bc042e90b21e7834040aeed92ddf1d85bc048eefa16e783404031708ad8f1d85bc0dfb941fee3834040ae1e413bf1d85bc032b89c01e483404090c07a37f1d85bc0f81bedb8e1834040a3be767aefd85bc033d879c0e1834040
  bbox:
  - -111.3897623
  - 33.030326
  - -111.3895325
  - 33.030491
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002628 — Henry, C. D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

1889 Queen Anne fired-brick house, inventory form in Photos PDF (Text not digitized): 1 story, 40x30 ft main block, gable roof sheet-metal sheathing, box cornice, 2/2 wood double-hung windows in segmental-arched openings, corner entry, corner porch with wood columns, stone foundation. Photo: cross-gable massing, light brick walls, pale metal roof, small ridge chimney.

## Match decision

Chosen GERS `15410c2d-55c8-46aa-a690-2c21e4eaf5fb` v4, score 36.2, dist 3.8 m,
area 324 m², sources Microsoft ML Buildings, margin 17.4 over next
candidate (score 18.8, 152 m²).
awaiting judge; footprint 324m2 far exceeds 40x30ft (111m2) inventory block - ML footprint appears merged with additions/outbuildings; stage-5 modelled at documented size centred on anchor, footprintProblem likely merged/too-big. Anchor = footprint ring vertex-mean (-111.3896507, 33.0304044), never the NRHP point
(-111.38949170099994, 33.03034449300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -89.4°,
   modelled extent 18.1×21.3 m, front +v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.74, 0.55, 0.42, 1] / roof [0.62, 0.64, 0.66, 1] / accent [0.25, 0.32, 0.28, 1], texture brick,
from the documented materials above (not generic tan). Heights eave 3.6 m /
total 6.2 m from nomination form, photo proportion and Overture height
4.425506114959717. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank merged 324 m2 outline to documented 40x30 ft block centred on anchor, denser regular arched windows all walls, corner porch/entry legible, light fired-brick palette. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002628 Henry, C. D., House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 324 m2 merged ML footprint modelled at full extent, nearly 3x the 40x30 ft (111 m2) inventory block, so the house reads as sprawling cross-gable wings
footprintProblem: merged

## Critique
Cross-gable massing, corner porch on wood columns, ridge chimney and pale sheet-metal roof are present and match the photo in kind. But the modelled extent (18.1x21.3 m) dwarfs the documented block, segmental-arched 2/2 windows are sparse (5 win calls, several reading as thin triangles in render), corner entry is not legible, and walls render tan rather than light fired brick. Match score 36.2/dist 3.8 m is defensible; size is not.

## Regression / detail check
Windows regular but too few for the enlarged walls; silhouette cross-gable correct, porch/chimney present, no dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint itself is a 324 m2 merged outline vs documented 40x30 ft (111 m2) block, even though stage-5 now models at documented size; corner porch/entry remain small
footprintProblem: merged

### Critique
Cross-gable Queen Anne mass, pale sheet-metal roof, ridge chimney, corner porch on wood columns and denser segmental-arched windows now match inventory/photo in kind; light fired-brick palette in README (renderer tan/texture-blind). Match score 36.2/dist 3.8 m defensible, footprint size is not.

### Regression / detail check
Regression/detail: shrink from stage-3 sprawl is a clear improvement, openings more regular, porch/chimney retained, no unevidenced complexity added. Window bowties are painter artefacts; no black bands/detached parts.
