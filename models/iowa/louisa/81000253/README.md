---
nrhp_ref: '81000253'
name: Louisa County Courthouse
state: iowa
county: Louisa
city: Wapello
address: Main St.
gers_id: 1a9c9b29-6462-464f-8995-39ac4def314b
status: held
held_reason: "independent re-judge mean 3.40; flat parapet roof now legible but eagle panels token and side/rear fenestration regularised, not evidenced; see JUDGE.md Re-Judge"
footprint_problem: none
lon: -91.18611602
lat: 41.17871924
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000253
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: "independent re-judge mean 3.40; flat parapet roof now legible but eagle panels token and side/rear fenestration regularised, not evidenced; see JUDGE.md Re-Judge"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.18611602
  lat: 41.17871924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000008f0a52dfe8cb56c05546c8e5e4964440b707c666eccb56c0864666e4e2964440ed992501eacb56c09d4b7155d9964440fb3c4679e6cb56c06c4bd356db9644408f0a52dfe8cb56c05546c8e5e4964440
  bbox: [-91.18631744384766, 41.17850112915039, -91.18592834472656, 41.178863525390625]
publishable: false
---

# 81000253 - Louisa County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures; windows are
regular rectangles/arches at evidenced bay rhythm. Index/county README are the
coordinator's; not touched here (any GERS reassignment below is for the
coordinator to apply). Status: **held, HELD pending independent re-judge (stage-5 candidate)**.
NPS PDFs cache-first in iowa nps-cache, sequential paced fetch, no 429.

## Evidence (nomination Section 7 / inventory read; photos viewed where digitized)

1928 courthouse (site of 1854 predecessor), brick, simplified Art Deco: symmetrical, slightly advanced end pavilions whose front facades carry large geometric forms and large panels with stylized eagles. Photo 1 (1980): long symmetrical front, central entrance, five tall grouped window bays over two main floors in stone-trimmed centre, end pavilions with triple narrow windows and eagle panels above, flat parapet with central stone tablet, brick chimney behind centre. Inventory: Main St between Franklin and Washington.

## Match decision

Index candidate 1a9c9b29 accepted: point-in-footprint, score 90, 669 m2 rotated rectangle 34.4x19.2 m (front NE, u axis -69.1 deg). footprintProblem: none. Anchor unverified (ring vertex-mean).

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Brick with pale stone centre/trim, flat roof behind parapet. Eave 11.0 m, parapet/tablet 12.6 m (photo proportion).

## Gaps

- Rear elevation inferred regular; eagle panels are plain stone panels with disc motif, not sculpted eagles; parapet/roof behind tablet estimated.
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 3.00 (massing/roof 2.0, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 4.0); verdict HELD, footprint_problem none. Symmetrical brick front with grouped central bays, end pavilions, central entrance/steps, chimney and stone centre read, and footprint fits (34.4x19.2 m, point-in), but render carries a large steep hip roof covering the whole block vs flat roof behind parapet with central stone tablet in 1980 photo/inventory — silhouette is wrong and contradicts README palette. Eagle panels are token discs, pavilions barely advanced, side 4x2 fenestration invented-regular. Largest discrepancy: hip roof. Fix: replace hip with flat roof behind parapet + tablet, advance end pavilions with triple narrow windows and legible eagle panels/geometric forms, evidence side/rear bays. Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Flat roof made legible (stage-3 slab read as hip in render): roof slab inset behind a new parapet rim band 11.0-11.65 m with central stone tablet retained; end pavilions advanced 0.65->1.3 m with triple narrow regular windows (0.85 m), larger eagle panels (3.4 m panel, 1.7 m disc) and geometric stepped forms; flanking/centre sash narrowed to regular 1.45/1.35 m so bays do not merge into strips; chimney lowered 15.0->13.2 m to match total height. Regression: bay rhythm/heights unchanged, windows regular; side/rear fenestration still regularised, not evidenced. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos from nps-cache (inventory read: simplified Art Deco, advanced end pavilions, geometric forms/eagle panels; 1980 front photo viewed), stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.40** |

Verdict: **HELD** (ships with quality noted; iterate up to 10 rounds while improving).
footprint_problem: none
held_reason: "independent re-judge mean 3.40; flat parapet roof now legible but eagle panels token and side/rear fenestration regularised, not evidenced; see JUDGE.md Re-Judge"

Critique / largest discrepancy / fix instructions: Stage-5 fixes land: roof is now an inset flat slab behind a parapet rim band with central stone tablet (render triangulation/shading over the slab not counted as a hip), end pavilions advanced 1.3 m with triple narrow windows, larger eagle panels/geometric forms, sash narrowed/regular, chimney lowered. Symmetrical brick front, stone centre, entrance/steps and footprint (34.4x19.2 m, point-in) read vs photo. Still below bar: eagle panels remain plain panels with disc motif, not stylized eagles; front grouped tall bays are narrower/more numerous than the five wide grouped bays in the 1980 photo; side/rear fenestration is invented-regular. Largest discrepancy: front bay/eagle identity detail. Fix: widen/regroup front bays to photo rhythm, make eagle panels legible geometric relief, evidence side/rear bays.

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
