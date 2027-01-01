---
nrhp_ref: '79003698'
name: Bethel Church
state: iowa
county: Louisa
city: Morning Star
address: NE of Morning Star, off US 61
gers_id: f8898182-88d5-48ec-9ee5-7378990eedd3
status: held
held_reason: "independent re-judge mean 3.00; historic 7.0x11.7 m modelled but Overture outline 8.5x19.7 m excess length unresolved (wrong-shape); see JUDGE.md Re-Judge"
footprint_problem: wrong-shape
lon: -91.18770446
lat: 41.10993308
eave_height_m: 4.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003698
quality:
  verdict: HELD
  score: 3.00
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "independent re-judge mean 3.00; historic 7.0x11.7 m modelled but Overture outline 8.5x19.7 m excess length unresolved (wrong-shape); see JUDGE.md Re-Judge"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.18770446
  lat: 41.10993308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000527fbdc202cc56c0d8f4a0a0148e4440da17755204cc56c08afb3493148e444028e3ce3b04cc56c07b606cc60e8e44409f4a17ac02cc56c05e19afd40e8e4440527fbdc202cc56c0d8f4a0a0148e4440
  bbox: [-91.1877670288086, 41.109825134277344, -91.18766021728516, 41.110008239746094]
publishable: false
---

# 79003698 - Bethel Church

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

1855, one-room rectangular limestone church 23 x 38.4 ft, side walls uncoursed rubble, end walls rubble ashlar, low-pitched gable roof with narrow returned cornices, sides five bays, originally 9/6 sash now boarded, stone lintels/sills, recessed entrance in south end under wide flat lintel, slight quoining from larger corner stones; rural, cemetery on three sides, iron fence (1861) along gravel road at south. Photo 1: long rubble side, five boarded openings, entrance at left (south) end.

## Match decision

Index candidate f8898182 accepted for identity (point-in-footprint, score 90) but footprintProblem: wrong-shape - outline 8.5x19.7 m (157 m2) vs stated 7.0x11.7 m; excess length may be ML inflation or an unrecorded extension. Modelled on full outline so it roots correctly, 5 bays spread over the length; anchor unverified.

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Rubble limestone, dark low gable roof, pale boarded sash. Eave 4.3 m, ridge 6.4 m (photo proportion; Overture height 4.70 m).

## Gaps

- Length discrepancy unresolved; boarded windows modelled pale; no belfry in nomination/photo, none modelled.
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 2.80 (massing/roof 2.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.0); verdict HELD, footprint_problem wrong-shape. One-room limestone gable church with five boarded side bays, south-end recessed entrance and pale lintels reads, but modelled on full 19.7 m outline it is a long barn vs nomination 23x38.4 ft (7.0x11.7 m) — proportions/bay spacing stretched ~68% in length, roof mass consequently oversized; gable-end window above door is unevidenced in text/photo. Largest discrepancy: footprint length. Fix: verify outline vs extension/ML inflation (rematch/imagery), model historic 11.7 m length or document extension, remove/evidence gable window, keep returned cornices/quoining legible. Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Modelled historic size instead of full outline: walls/roof now 7.0x11.7 m (23x38.4 ft) rooted at the south entrance end (u -4.25..2.75, v -11.8..-0.1), five regular boarded bays each side at 2.3 m spacing, removed unevidenced south gable window, returned-cornice band and corner quoining moved to historic corners. Regression: windows regular, entrance/lintel unchanged. Footprint problem remains wrong-shape: Overture outline 8.5x19.7 m excess length (extension vs ML inflation) unresolved, north excess outline now unmodelled. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos from nps-cache (Section 7 read: 23x38.4 ft, five bays, low-pitched gable, returned cornices, boarded 9/6 sash; photo viewed), stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.00** |

Verdict: **HELD** (ships with quality noted; iterate up to 10 rounds while improving).
footprint_problem: wrong-shape
held_reason: "independent re-judge mean 3.00; historic 7.0x11.7 m modelled but Overture outline 8.5x19.7 m excess length unresolved (wrong-shape); see JUDGE.md Re-Judge"

Critique / largest discrepancy / fix instructions: Stage-5 fix lands: walls/roof now historic 23x38.4 ft (7.0x11.7 m) rooted at south entrance end, five regular boarded bays at 2.3 m spacing, unevidenced gable window removed, returned cornice + quoining at historic corners; one-room limestone church proportions now read vs photo. But footprint fit fails the bar: Overture outline is 8.5x19.7 m, north excess now unmodelled and extension-vs-ML-inflation unresolved (wrong-shape retained); roof reads steep/tall and dark vs low-pitched gable in text/photo, and boarded windows are narrow slits vs wide boarded rectangles in photo. Largest discrepancy: unresolved footprint length. Fix: verify outline vs extension/imagery (rematch), document or model any extension, lower roof pitch, widen boarded sash to photo proportion.

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
