---
nrhp_ref: '73000735'
name: Columbus Junction School 1882-1920
state: iowa
county: Louisa
city: Columbus Junction
address: 122 E. Maple St.
gers_id: 9056178e-d617-4ef7-828b-f3865fe72fd2
status: held
held_reason: "independent re-judge mean 3.20; belfry/wing improved but roof/wing proportions and sash vs 1972 photo, reassigned GERS 9056178e needs coordinator index update; see JUDGE.md Re-Judge"
footprint_problem: none
lon: -91.36024449
lat: 41.27639794
eave_height_m: 8.3
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000735
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "independent re-judge mean 3.20; belfry/wing improved but roof/wing proportions and sash vs 1972 photo, reassigned GERS 9056178e needs coordinator index update; see JUDGE.md Re-Judge"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.36024449
  lat: 41.27639794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000e7a095c50ed756c0fd4b529962a344401c9ab2d30fd756c06e916a8e62a34440450257c30fd756c08250830e5fa344400bd9d4d40dd756c07646a5225fa344402f3c8ace0dd756c083b2dfc95da3444083401d450cd756c08eeacfd95da34440e89260600cd756c09db3aaca63a344402e7e09cb0ed756c02c4080b163a34440e7a095c50ed756c0fd4b529962a34440
  bbox: [-91.36034393310547, 41.27629852294922, -91.36012268066406, 41.2764892578125]
publishable: false
---

# 73000735 - Columbus Junction School 1882-1920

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

1882 school (to 1919/20), two-storey brick, one large block with one wing on the south side, broad cornice below hip roof on diagonal brackets, star clamps/tie rods, original sash glass, brick-and-limestone window-arch voussoirs, prominent belfry (non-extant in 1973 nomination; reconstructed since, per secondary summary). Photo 1 (1972, from south and a little west, Maple St foreground): bracketed eaves, tall arched sash in regular bays, projecting south entrance wing, chimney.

## Match decision

REASSIGNED: index top candidate 2e8fa944 (33.4 m2, 7.3x6.5 m, score 27.8, 12.2 m) rejected - far too small for a two-storey school/community building. 9056178e-d617-4ef7-828b-f3865fe72fd2 (291 m2, 18.2x20.3 m, Overture height 8.26 m, ~38 m SE of NRHP point, south side to Maple St) fits large-block-plus-south-wing form: main block with SE south projection in outline. Coordinator must update index GERS 2e8fa944 -> 9056178e (index not touched here). footprintProblem: none for reassigned outline; anchor unverified.

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Red brick, limestone arch trim, dark hip roof. Eave 8.3 m (Overture height 8.26 m), ridge 11.2 m, belfry cap 14.6 m.

## Gaps

- South-wing/main-block split read from outline; belfry is the reconstructed one (form estimated); rear fenestration regularised.
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 2.80 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0); verdict HELD, footprint_problem none. Two-storey brick block + south wing + hip roof + chimney read, but south entrance wing is modelled near main-eave height with its own hip vs the lower bracketed/flat-capped wing in the 1972 south photo, main hip is steep/pyramidal, and the prominent (reconstructed) belfry is absent/token dormer behind ridge. Windows are tall round-arched vs segmental/rectangular sash with brick-and-limestone voussoirs in photo/text. Largest discrepancy: missing belfry + wing height. Fix: lower south wing to photo proportion with bracketed cornice, add legible belfry, flatten hip, change sash to photo proportions with arch trim; coordinator must apply GERS reassignment 2e8fa944 -> 9056178e in index (NRHP point 38 m north, identity by size/form/address convergence). Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Lowered south wing 7.6->6.4 m with flat cap slab instead of its own hip and bracketed cornice at 5.95-6.4 m (upper wing sash 4.45-6.0 m); made belfry legible: widened 3.2->4.2 m, walls 8.6-13.0 m clear of the ridge, arches on all four faces, cornice band, cap to 15.4 m; flattened main hip (ridge 11.2->10.4 m, inset 5.5->7.0); sash changed tall round-arch to regular rectangular 1.35 m with trim frames (segmental-arch voussoir reading) at unchanged bay rhythm/heights. Regression: windows regular, no bay/heights regression; GERS reassignment 9056178e still needs coordinator index update. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos from nps-cache (Section 7 read: two-storey brick, prominent non-extant belfry; 1972 south photo viewed), stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: **HELD** (ships with quality noted; iterate up to 10 rounds while improving).
footprint_problem: none
held_reason: "independent re-judge mean 3.20; belfry/wing improved but roof/wing proportions and sash vs 1972 photo, reassigned GERS 9056178e needs coordinator index update; see JUDGE.md Re-Judge"

Critique / largest discrepancy / fix instructions: Stage-5 fixes land: belfry now legible and prominent (widened, arches all faces, cornice, cap clear of ridge, per text), south wing lowered with flat cap + bracketed cornice, main hip flattened, sash regular rectangular with trim at unchanged rhythm. Still, modelled south wing is broader/taller than the small bracketed projection in the 1972 photo, main hip remains steep/dark vs the photo's low wide-eaved roof, and sash stay tall/narrow vs segmental sash with brick-and-limestone voussoirs. Largest discrepancy: wing/roof proportion vs photo. Fix: shrink/lower south wing to photo proportion, widen eaves/brackets and flatten hip further, widen sash with segmental-arch trim; coordinator must apply GERS reassignment 2e8fa944 -> 9056178e in index (identity by size/form/address convergence, NRHP point ~38 m north).

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
