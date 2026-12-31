---
nrhp_ref: '99001065'
name: Ellis, George, House
state: arizona
county: maricopa
city: Scottsdale
address: 105 Cattle Track
gers_id: fd7b42b7-ed42-45b7-a1ac-ccca12a5ec8a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.91660365
lat: 33.52540083333333
eave_height_m: 2.5
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001065
sculpt: sculpt.py
anchor:
  lon: -111.91660365
  lat: 33.52540083333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c7cfebf4a8fa5bc023fa10af46c3404096708d74abfa5bc0a07719b446c34040498e2a79abfa5bc0b5ccd88640c340405bfcb7dcaafa5bc0200d028640c34040795a7ee0aafa5bc0882cd2c43bc34040d9092fc1a9fa5bc0caed4dc23bc340400eaac3c0a9fa5bc0bd6da6423cc34040d43b269ca7fa5bc040f09d3d3cc34040751ce49aa7fa5bc0ab58a1ed3dc34040d335ee28a9fa5bc0fe56fcf03dc3404056b8e523a9fa5bc0d1a5c9d644c34040f14e99f6a8fa5bc0d1a5c9d644c34040c7cfebf4a8fa5bc023fa10af46c34040
  bbox:
  - -111.9167159
  - 33.5252612
  - -111.9164798
  - 33.5255952
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001065 — Ellis, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Main Ellis house (Building 1): one-story redwood home, zoned plan, bedroom zone north separated from kitchen/living south by central roofed screened breezeway, two broad roomblocks connected by slender breezeway strap (saddlebags), low-pitched roof wide eave overhangs, glazing shaped to gable ends, strings of horizontally sliding wood windows, four corner/cantilevered fireplaces (two south block, one breezeway, one north block), low ceilings. Photos 1-4 viewed (porch/adobe secondary building also shown).

## Match decision

Chosen point-in-footprint candidate score 90.0, dist 0.0m, area 480.0m2, height 3.37m, margin 65 over next. Footprint is merged/oversize for the main house alone (compound buildings merged); identity_held and model shrunk to documented saddlebag roomblocks+breezeway inside footprint bbox.
Chosen GERS `fd7b42b7-ed42-45b7-a1ac-ccca12a5ec8a` v2, score 90.0, dist 0.0 m,
area 480.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.91660365, 33.52540083333333), never the NRHP point
(-111.91657680199995, 33.52546257100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   every range roofed (gable/hip/shed/flat-parapet as documented, valleys at junctions).
2. Openings/features: dense strip-panel openings (≤1.1 m wide) on modelled outer
   walls only, doors/porches/balcony/breezeway as documented; accent is dark glass only.
3. Refinement: parapets, vigas/trellis/pilasters, chimneys capped within total height,
   pale flat-roof insets; terracotta only where documented.

Heights eave 2.5 m / total 3.9 m. WALL [0.48, 0.3, 0.2, 1], ROOF [0.34, 0.27, 0.21, 1],
texture clapboard; write_model stage=3 with texture/wall-color from stage 3.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 99001065 Ellis, George, House

Independent judge (did not sculpt). Evidence: cache-az8-14 nomination Text Section 7 + Photos 1-4, README/sculpt.py palette WALL [0.48,0.30,0.20] clapboard / ROOF [0.34,0.27,0.21], candidate.gltf render. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass mean>=3.5, none<3, footprint>=3. Identity cap applied: merged compound footprint caps footprint at 2 despite point-in score 90.

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint is a merged 480 m2 compound polygon and the shrunk saddlebag model does not fill/root in it, so placement/scale within the compound is assumptive; breezeway reads open/unroofed-screenless rather than central roofed screened strap
footprintProblem: merged

## Critique
Two broad one-story roomblocks joined by slender breezeway, low-pitched wide-eave roofs, horizontal window strings, gable-end glazing and four fireplaces/chimneys capture the documented saddlebag idea and low ceilings. Openings still render as dark X panels, screened breezeway/pergola detail from photos is weak, and dark redwood-brown walls+roof are monotonous vs photo brick/adobe secondary elements (main house redwood is documented, so palette is plausible but flat). Compound secondary buildings are excluded, correctly for Building 1, but merged footprint remains.

## Regression / detail check
Horizontal window regularity good; silhouette low gables correct, chimneys present (four), no dormers/signage expected. No complexity regression beyond panel rendering.

## Re-judge (stage-5, separate re-judge)
Candidate hash verified equal to rounds/stage-5.gltf (md5 0ef8e7b7242bb331e6b4822fe3628984); no rebuild needed. Compared stage-5 render vs cache-az8-14 Section 7/photos 1-4 and vs stage-3. Identity cap retained: merged 480 m2 compound footprint caps footprint fit at 2 despite point-in score 90; fix did not change footprint/rooting.
Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged compound footprint — shrunk saddlebag model does not fill/root in the 480 m2 polygon, so placement/scale within the compound remains assumptive
footprintProblem: merged
Critique: Stage-5 fixes the prior largest model discrepancy: the central breezeway now reads as a roofed screened strap (dark screen planes, posts/rails, gable roof, pergola slats) joining two broad one-story roomblocks, with low-pitched wide-eave roofs, horizontal window strings, gable-end glazing, and fireplaces/chimneys capturing the documented saddlebag plan. Openings still render as dark X panels, and dark redwood-brown walls+roof remain monotonous/flat vs photo brick/adobe secondary elements (main-house redwood is documented, so palette is plausible). Compound secondary buildings correctly excluded for Building 1.
Regression/detail: Clear improvement vs stage-3 with no unevidenced complexity — screened breezeway/pergola are documented, horizontal window regularity retained; low-gable silhouette correct, chimneys present, no dormers/signage expected.
