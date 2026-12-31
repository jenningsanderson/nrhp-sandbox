---
nrhp_ref: '86002633'
name: Warner, P. C., First House
state: arizona
county: pinal
city: Florence
address: 310 Third St.
gers_id: 4df3c464-fbcb-4836-9f03-b56e1cc34b6a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3854997
lat: 33.0371543
eave_height_m: 3.4
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002633
sculpt: sculpt.py
anchor:
  lon: -111.3854997
  lat: 33.0371543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bab99d22acd85bc0ea663513c2844040311bae1facd85bc019ff3ee3c28440400dfa7722add85bc013fa4fedc2844040fbd3a12eadd85bc086efb380bf8440400e034ccfaad85bc0aa3b6068bf844040a9c711c6aad85bc09d6dc905c2844040bab99d22acd85bc0ea663513c2844040
  bbox:
  - -111.3855702
  - 33.0370913
  - -111.3854232
  - 33.0371987
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 86002633 — Warner, P. C., First House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1879 Sonoran house, inventory form in Photos PDF (Text not digitized): 1 story, 24x24 ft, adobe with stucco, flat roof sheet metal, parapet eaves, 6/1 wood double-hung windows, center entry wood panel with transom, no porch, stone foundation. Photo: long low parapeted stucco facade under trees, flat roof.

## Match decision

Chosen GERS `4df3c464-fbcb-4836-9f03-b56e1cc34b6a` v4, score 32.6, dist 7.4 m,
area 135 m², sources Microsoft ML Buildings, margin 22.8 over next
candidate (score 9.8, 335 m²).
awaiting judge; identity_held - score 32.6 below 34, nearest footprint 7.4m with large margin, assumptive match; footprint 135m2 vs 24x24ft (53m2) suggests additions/ML overreach. Anchor = footprint ring vertex-mean (-111.3854997, 33.0371543), never the NRHP point
(-111.38534505899997, 33.03712257800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -1.4°,
   modelled extent 13.5×11.6 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.85, 0.76, 0.62, 1] / roof [0.58, 0.6, 0.6, 1] / accent [0.38, 0.3, 0.22, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.4 m /
total 3.9 m from nomination form, photo proportion and Overture height
2.668274164199829. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank 135 m2 L outline to documented 24x24 ft parapeted flat-roof block, centre entry with transom legible, dense regular 6/1 windows; identity_held retained. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002633 Warner, P. C., First House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: 135 m2 L-shaped footprint modelled whole vs 24x24 ft (53 m2) Sonoran block; identity assumptive (score 32.6, 7.4 m)
footprintProblem: too-big

## Critique
Flat sheet-metal roof with parapet eaves, plain stucco and no porch are correct for the c.1879 Sonoran house, and palette is apt. But the long L massing, sparse 6/1 windows and illegible center entry with transom do not match the small parapeted facade in the tree-obscured photo; rear bathroom addition may explain part of the excess only.

## Regression / detail check
Windows sparse; silhouette flat/parapet correct but plan oversized, no chimney/dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 135 m2 footprint vs 24x24 ft (53 m2) Sonoran block and assumptive identity (score 32.6, 7.4 m) cap fit, despite stage-5 modelling the documented parapeted block
footprintProblem: too-big

### Critique
Flat sheet-metal roof, parapet eaves, plain stucco, no porch, centre entry and denser 6/1 windows now match inventory/photo form; palette apt. Entry transom and window proportions remain oversized/bowtie in render.

### Regression / detail check
Regression/detail: L-shaped sprawl removed, openings regularised, no evidenced deletion. No chimney/dormer/signage expected; no black bands or detached parts.
