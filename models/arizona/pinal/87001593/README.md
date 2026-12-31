---
nrhp_ref: '87001593'
name: Pierson, Adrian, House
state: arizona
county: pinal
city: Florence
address: E. Sixth St. and US 89
gers_id: 86b19fd6-d81e-4648-93eb-c478363b37f1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3793776
lat: 33.0357694
eave_height_m: 3.2
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001593
sculpt: sculpt.py
anchor:
  lon: -111.3793776
  lat: 33.0357694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006aa33a1d48d85bc09d41e84592844040db02f85d47d85bc020c4df409284404076c7bd5447d85bc0f5f00ae9958440403a08951348d85bc0726e13ee958440406aa33a1d48d85bc09d41e84592844040
  bbox:
  - -111.3794015
  - 33.0357133
  - -111.3793537
  - 33.0358255
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001593 — Pierson, Adrian, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1912 Late Transitional house, inventory form in Photos PDF + Section 7: 1 story, 30x24 ft, adobe stucco, hip roof metal, exposed rafters, 1/1 wood double-hung windows, off-center wood-panel entry, no porch, stone foundation. Photo: low hip metal roof, plain stucco, chimney, north facade main.

## Match decision

Chosen GERS `86b19fd6-d81e-4648-93eb-c478363b37f1` v4, score 15.7, dist 24.3 m,
area 52 m², sources Microsoft ML Buildings, margin 2.9 over next
candidate (score 12.8, 116 m²).
awaiting judge; identity_held strongly - score 15.7, nearest 24.3m, footprint 52m2 and only 4.3m deep vs 30x24ft (67m2) inventory, possible wrong/replaced building, assumptive nearest sculpted and flagged. Anchor = footprint ring vertex-mean (-111.3793776, 33.0357694), never the NRHP point
(-111.37912713199995, 33.03560824400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.0°,
   modelled extent 12.4×4.2 m, front +v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.85, 0.77, 0.63, 1] / roof [0.62, 0.64, 0.64, 1] / accent [0.36, 0.28, 0.2, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.2 m /
total 4.9 m from nomination form, photo proportion and Overture height
3.1677615642547607. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): remodelled as documented 30x24 ft low-hip house, dense regular 1/1 windows, off-center entry; identity_held strongly retained. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 87001593 Pierson, Adrian, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/4/1 = 2.20
Verdict: HELD
Largest discrepancy: identity_held strongly: score 15.7 at 24.3 m, 52 m2 footprint only ~4.3 m deep vs 30x24 ft (67 m2) house - possible wrong/replaced building
footprintProblem: wrong-building

## Critique
Low hip metal roof, plain stucco and chimney match the Late Transitional description in kind, but the long shallow modelled block, sparse 1/1 windows and illegible off-center entry do not match the north-facade photo proportions. Palette is apt; identity/footprint are not defensible enough to pass.

## Regression / detail check
Windows sparse; silhouette elongated hip vs compact house, chimney present, no porch/dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/4/1 = 2.60
Verdict: HELD
Largest discrepancy: identity_held strongly: score 15.7 at 24.3 m, 52 m2 footprint only ~4.3 m deep vs 30x24 ft (67 m2) house - possible wrong/replaced building
footprintProblem: wrong-building

### Critique
Stage-5 compact low-hip metal roof, plain stucco, chimney, denser 1/1 windows and off-centre entry match Late Transitional description in kind; palette apt. Form improvement cannot cure identity/footprint indefensibility.

### Regression / detail check
Regression/detail: shallow elongated stage-3 block corrected, openings regularised, no evidenced deletion. Entry/features plain/token; no porch/dormer/signage expected, no black bands.
