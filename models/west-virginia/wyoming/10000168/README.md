---
nrhp_ref: '10000168'
name: Wyco Church
state: west-virginia
county: wyoming
city: Mullens
address: DR 12/1 apx. 1 mile N. of CR 16
gers_id: 10285239-5f0a-41b4-bb9e-6b260048179d
overture_version: 4
status: finished
held_reason: null
lon: -81.343466
lat: 37.600492
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000168
anchor:
  lon: -81.343466
  lat: 37.600492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002672c119fc5554c0bd378600e0cc4240c078060dfd5554c007b47405dbcc4240b532e197fa5554c0ba4a77d7d9cc42401b2c9ca4f95554c070ce88d2decc42402672c119fc5554c0bd378600e0cc4240
  bbox:
  - -81.34357
  - 37.600398
  - -81.343362
  - 37.600586
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000168 — Wyco Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.
Stage 5 fix round (WV3b HELD): walls re-rooted to documented 34x47 ft (14.3x10.4 m) centred in the oversize ML footprint (surplus = stair/hillside overreach); recessed entrance with double doors/lancet transom, large side-approach staircase with concrete rails; east basement entrance/coal chute, rear basement pair, diamond west-dormer and triangular rear-gable windows, brick chimney. `rounds/stage-5.gltf` = `candidate.gltf`, pending re-judge.

## Evidence

c.1917 Late Gothic Revival Wyco Church, 34x47 ft: rectangular wood-clapboard building, front gable roof with cornice returns, cut sandstone foundation, lancet windows, prominent recessed arched entrance on south front with large staircase, lancet flanking each side, decorative gable vent; east elevation gable wall dormer + exterior brick chimney with two lancets each side; west elevation four lancets over basement windows with diamond dormer window; rear three lancets. Photos PDF is a not-digitized placeholder; form from Section 7 text only.

## Match decision

Top candidate score 36.4, dist 3.6 m, no Overture name, next candidate 390 m away. Identity accepted on proximity/isolation, but footprint 17.6x13.8 m (243 m2) is oversize vs nomination 34x47 ft (10.4x14.3 m, 148 m2) - ML footprint inflated, possibly including entrance stair/hillside. Model rooted in footprint plan with proportions flagged; confidence medium.
Anchor = footprint ring vertex-mean (-81.343466, 37.600492),
never the NRHP point [-81.34335716699997, 37.60047072200007]. Footprint 242.6 m2,
dist 3.6 m, score 36.4, sources ['Microsoft ML Buildings'],
name None. Second candidate: 9d52a28a score 0.0 area 174.2 name None.
Confidence: medium (oversize footprint, photos placeholder). Footprint problem: oversize vs nomination dimensions (243 vs 148 m2).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.6 m. Eave 4.4 m / total 7.6 m from single tall sanctuary story + basement and steep front gable in Section 7; no Overture height. Heights scaled to footprint width, so ridge may read high vs the 34 ft building.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 10000168 Wyco Church

Independent judge (did not sculpt). Evidence: nomination Text Section 7 in cache-wv3 (c.1917 Late Gothic Revival, 34x47 ft rectangular wood-clapboard church, front gable roof with cornice returns, cut sandstone foundation, lancet windows, recessed arched south entrance with large side-approach staircase and concrete rail, lancet flanking each side, decorative gable vent; east gable-wall dormer, exterior brick chimney, two lancets each side, basement entrance/coal chute; west four lancets over three basement windows with diamond dormer window; rear three lancets, triangular gable window, two basement windows); Photos PDF not-digitized placeholder, text-only form; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Front-gable sanctuary block, steep roof and both gable-wall dormers read correctly, but plan is modelled 17.6x13.8 m against documented 47x34 ft (14.3x10.4 m), so the church is squat and over-wide and the ridge/eave proportions are stretched. |
| Openings/bays | 3.5 | Lancet counts follow Section 7 (front pair, west four, east four flanking chimney, rear three, gable vent); basement windows are token slots in the plinth, east basement entrance/coal chute and rear basement pair absent, diamond/triangular gable windows simplified to plain lancets. |
| Features | 3.0 | Exterior chimney, dormers, cornice band and entrance steps present; entrance is a flat gothic slot, not recessed with paneled double doors/lancet tracery transom, and the large staircase with side approaches and concrete rail is a small 4-step stoop. |
| Materials/color | 3.5 | Pale clapboard, dark asphalt roof and stone foundation band correct family; brick chimney reads wall-coloured, foundation not cut sandstone. |
| Footprint fit | 2.5 | Identity accepted on 3.6 m proximity/isolation, but 243 m2 ML footprint is c.64% over the documented 148 m2 and was rooted into the walls rather than treated as stair/hillside overreach. |

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Oversize footprint drives an over-wide, over-long church (17.6x13.8 m vs documented 34x47 ft), distorting every proportion despite correct lancet rhythm.

Specific fix instructions:
- Re-root walls to documented 14.3x10.4 m centred in the footprint, flag the ML overreach (stair/hillside), and re-pitch the gable/dormers to the narrower span.
- Recess the south entrance with double doors and lancet tracery transom; build the large staircase with side approaches and concrete rail.
- Add east basement entrance/coal chute and rear basement windows at full basement height; make west dormer window diamond and rear gable window triangular; colour chimney brick.
- Regression/detail pass: lancet regularity evidence-based, no regression; silhouette gable/dormers/chimney correct, no spire-type error. No prior judged round.

footprintProblem: too-big

## Re-judge (stage 5, independent)
Evidence re-checked: cache-wv3 nomination Text (Photos not digitized), README stage-5 note, sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf). Walls re-rooted to documented 34x47 ft (14.3x10.4 m) centred in the oversize ML footprint, recessed double-door entrance with lancet transom, large side-approach staircase/concrete rails, east basement entrance/coal chute, rear basement pair, diamond west-dormer and triangular rear-gable windows, and brick chimney all present; regression check: lancet rhythm regular, gable/dormer/chimney silhouette correct, no spire-type error.
Scores: Massing/roof 3.5, Openings/bays 4.0, Features 3.5, Materials/color 3.5, Footprint fit 3.0.
Final scores: 3.5/4.0/3.5/3.5/3.0 = 3.60
Verdict: PASS
Largest discrepancy: ML footprint remains oversize versus the documented church plan; the surplus is now explicitly treated as stair/hillside overreach rather than wall extent.
footprintProblem: too-big
