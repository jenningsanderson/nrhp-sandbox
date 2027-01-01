---
nrhp_ref: '74002020'
name: French Creek Presbyterian Church
state: west-virginia
county: upshur
city: French Creek
address: Rte. 2
gers_id: d4935c55-1afd-45ff-874c-567db5bdd919
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.3018443625
lat: 38.885028575
eave_height_m: 4.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002020
anchor:
  lon: -80.3018443625
  lat: 38.885028575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f45377c0501354c0ebba01b04b7143401d99a2b7531354c04bafcdc64a7143408e829664531354c03a36a73748714340dc679599521354c04097ba7548714340b863a021521354c0062f55c44471434090c250e24e1354c0596f2fc4457143400de198654f1354c0e02c25cb49714340f5f75278501354c028976b7649714340f45377c0501354c0ebba01b04b714340
  bbox:
  - -80.3019847
  - 38.8849111
  - -80.3016897
  - 38.8851223
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002020 — French Creek Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

1866 frame church, white weatherboard, stone foundation, central rectangular unit 50x40 ft, gable roof, 4 windows each side (4/2 sash), 2 entrance doors south gable end with 4-section overlights, belfry with slightly arched roof, 1950s NW Sunday-school addition similar in style. Photo: plain white 1-room church, 4 tall side windows, square belfry at front gable.

## Match decision

Dist 5.7 m score 34.3, 370 m2 footprint = church + 1950s addition merged (flagged); both volumes modelled, addition lower.
Anchor = footprint ring vertex-mean (-80.3018443625, 38.885028575),
never the NRHP point [-80.30169740899998, 38.88510998000004]. Footprint 369.6 m2,
dist 5.7 m, score 34.3, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 9.4 m from nomination
description + photo proportion; Overture height None not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: tall square belfry with 2-stage slightly arched cap and arched openings all faces, addition lowered with valley flashing, four-section overlights over both doors. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 74002020 French Creek Presbyterian Church

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (1866 white weatherboard frame church, stone foundation, 50x40 ft rectangular unit, gable roof, 4 windows each side 4/2 sash, 2 south entrance doors with four-section overlights, belfry with slightly arched roof, 1950s NW Sunday-school addition), photo (plain white church, 4 tall side windows, tall square belfry at front gable), render-74002020.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Gabled nave plus lower addition present, but roofs intersect in a messy valley and addition massing overwhelms the 50x40 ft unit. |
| Openings/bays | 3.5 | Four side windows and two front doors correct; overlights/sash division not readable. |
| Features | 2.0 | Belfry collapsed to a small flat box on the roof — the identifying tall square belfry with slightly arched cap is effectively absent. |
| Materials/color | 3.5 | White weatherboard and dark roof correct; stone foundation token. |
| Footprint fit | 3.0 | 369.6 m2 footprint merges church and 1950s addition; both modelled but boundary/heights approximate. |

Final scores: 2.5/3.5/2.0/3.5/3.0 = 2.90
Verdict: HELD
Largest discrepancy: The tall front belfry shown in the photo is reduced to a low rooftop box, removing the church's main silhouette feature.

Specific fix instructions:
- Rebuild belfry as tall square tower at front gable with slightly arched (not flat/gabled) cap, proportioned from photo.
- Clean nave/addition roof intersection, lower addition, add four-section overlights over both doors.
- Regression/detail pass: four-window rhythm regular, no irregular-window regression; verify belfry is not a spire. No prior judged round.

footprintProblem: merged footprint — 369.6 m2 includes church plus 1950s NW addition

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.0 (gabled nave and lowered addition present, roofs still intersect in a heavy overlapping valley and addition overwhelms 50x40 ft unit); Openings/bays 3.0 (two front doors with steps/overlights token, side-window rhythm only partly readable in render); Features 3.0 (square belfry with arched openings/cap restored but still low and partly buried behind roof vs tall photo belfry above ridge); Materials/color 3.5 (white weatherboard/dark roof correct, stone foundation token); Footprint fit 3.0 (369.6 m2 merges church and 1950s addition). Regression: window rhythm regular where visible, belfry is not a spire.

Final scores: 3.0/3.0/3.0/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Belfry remains too low/buried versus photo and nave/addition roof intersection still dominates.
footprintProblem: merged footprint — 369.6 m2 includes church plus 1950s NW addition
