---
nrhp_ref: '87001594'
name: Truman--Randall House
state: arizona
county: pinal
city: Florence
address: 2010 S. Main St.
gers_id: 4b52ea66-3e50-4d5d-83da-890dc4a7564f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.388003
lat: 33.0270449
eave_height_m: 6.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001594
sculpt: sculpt.py
anchor:
  lon: -111.388003
  lat: 33.0270449
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000092241a7d6d85bc00675dbcf73834040b14170a6d3d85bc0667d14bf73834040d5a425a0d3d85bc0dbbbabc376834040a5a723dbd4d85bc0177838cb76834040e6689fd8d4d85bc02e58aa0b7883404039a6dd9ed6d85bc02853bb1578834040092241a7d6d85bc00675dbcf73834040
  bbox:
  - -111.3881014
  - 33.0269698
  - -111.3879166
  - 33.0271022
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

# 87001594 — Truman--Randall House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Sonoran adobe transformed to Eclectic bungalow, inventory form in Photos PDF (Text not digitized): 2 stories (full second story added early 1920s over adobe core, only such house in Florence), 30x20 ft, 50% adobe/50% frame, wood-shingle wall sheathing, gable roof wood shingles, exposed rafters, 8/8 wood double-hung windows, central glazed entry, veranda with round columns. Photos: two-story side-gable main block, one-story veranda, chimney, side addition.

## Match decision

Chosen GERS `4b52ea66-3e50-4d5d-83da-890dc4a7564f` v4, score 35.6, dist 4.4 m,
area 217 m², sources Microsoft ML Buildings, margin 12.5 over next
candidate (score 23.1, 281 m²).
awaiting judge; footprint 217m2 includes side addition. Anchor = footprint ring vertex-mean (-111.3880030, 33.0270449), never the NRHP point
(-111.38787074599998, 33.02701207000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -0.7°,
   modelled extent 17.1×14.4 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.88, 0.82, 0.72, 1] / roof [0.42, 0.36, 0.3, 1] / accent [0.34, 0.42, 0.38, 1], texture clapboard,
from the documented materials above (not generic tan). Heights eave 6.0 m /
total 8.3 m from nomination form, photo proportion and Overture height
3.605830430984497. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank to documented 30x20 ft two-story main block with lower distinguished side addition, dense 8/8 windows both floors, veranda across main block only. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 87001594 Truman--Randall House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 217 m2 footprint including side addition modelled at full extent vs 30x20 ft two-story main block; veranda/openings underscaled relative to mass
footprintProblem: too-big

## Critique
Two-story side-gable main block, one-story veranda with round columns, chimney and wood-shingle palette capture the only full-second-story Florence house in outline. But modelled mass is oversized, 8/8 windows/central glazed entry sparse, and side addition is not distinguished from the historic block.

## Regression / detail check
Windows sparse for two stories; silhouette two-story gable+veranda correct, chimney present, no dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 217 m2 footprint including side addition vs 30x20 ft two-storey main block caps fit; side-addition roof still competes with historic block
footprintProblem: too-big

### Critique
Two-storey side-gable main block, one-storey round-column veranda, chimney, distinguished lower side addition and denser 8/8 windows capture the full-second-storey Florence house better than stage-3. Wood-shingle palette plausible; central glazed entry/windows bowtie in render.

### Regression / detail check
Regression/detail: main block shrunk and openings densified, veranda/chimney retained, no unevidenced complexity. Addition mass/roof still overscaled; no black bands/detached dormer.
