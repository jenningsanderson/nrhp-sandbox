---
nrhp_ref: 78001028
name: Maui Jinsha Mission
state: hawaii
county: Maui
city: Wailuku
address: 472 Lipo St.
gers_id: 99c87352-50aa-4de8-b9c6-0e36e52569c1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; reassignment plausible not verified; footprint depth/axis vs
  nomination unresolved
lon: -156.4853109
lat: 20.904847375
eave_height_m: 3.6
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001028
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
    iteration continues; reassignment plausible not verified; footprint depth/axis
    vs nomination unresolved
  sculptor_agent: 4d5cc557-f12c-45ad-8e8c-c605b456397b
  judge_agent: 299ffd6b-792f-4772-b83b-1e747b93c15e
  fix_agent: 5ab634d2-e8c3-4ab4-9570-4a9b7abbecad
  rejudge_agent: 26c99013-fc25-406e-92f9-0e94482901b2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.4853109
  lat: 20.904847375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000e8548db9868f63c0c5d10b2da1e73440c62a4aae878f63c00712cab1abe7344034a4e59b888f63c0feeb81fba6e7344055ce28a7878f63c0922c16759ce73440e8548db9868f63c0c5d10b2da1e73440
  bbox:
  - -156.4854259
  - 20.9047311
  - -156.4851959
  - 20.9049636
publishable: false
---

# 78001028 - Maui Jinsha Mission

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final = stage 3,
judge later by separate agent). Rounds `rounds/stage-1.gltf`,
`stage-2.gltf`, `stage-3.gltf` (= candidate). Rendered `render.png` via
`pipeline/render_gltf_png.py`, compared with nomination photo. No generator,
no photo textures. Index/county README are coordinator's; not touched.

## Evidence
Section 7 read; Photos p.1 (torii/front), p.3 (side), shrine photo viewed. Details in sculpt.py docstring.

## Match decision
Nearest 783f26af irregular hexagon 25.2x14.5m and fe7550d1 1192m2 merged rejected; reassigned 99c87352 clean 21.6x14.2m rectangle = 60x30ft hall + 10x15ft shrine + verandah envelope, 13.4m from point.

## Stages
1 massing raised hall/verandah/shrine+hip & shrine gable; 2 posts/rail/shoji/steps; 3 katsuogi/chigi/lintel/vent.

## Gaps / held flags
reassigned; compass axis differs from nomination wording; torii/site shrines not modelled. Eave 3.6 m, total 7.4 m.

## Stage 5 fix round (judge HELD 2.70)
Shrine lowered/narrowed (body to 4.25 m, gable ridge 5.85 m, below hall
ventilated-gable ridge 6.7 m = new total); chigi shortened to stubs
0.33 m above shrine ridge, katsuogi shrunk; dark natural wood walls
(texture x baseColorFactor = [0.27,0.19,0.12]) and dark shingle roof;
lintel/vent dark instead of pale accent. `rounds/stage-5.gltf` saved,
render re-checked. FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 78001028 Maui Jinsha Mission

Independent judge (did not sculpt these models). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3 (SKILL.md judge loop). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/3.0/2.5/2.5/3.0 = 2.70
Verdict: HELD
Largest discrepancy: Elevated shrine mass and its tall thin chigi poles dominate the silhouette; nomination/photos show a lower shrine behind the hall with curved roof and explicitly shorter chigi, while the model's shrine gable (to 7.4 m) towers over the main hip roof.

Independent judge (did not sculpt). Evidence: Section 7 (60x30 ft hall, 10x15 ft shrine at east/rear elevated ~10 ft, hip roof with ventilated gables/shikoro-irimoya, shingle, ornamental ridgepole, open front verandah, elaborate steps, natural wood, shoji, carved lintels/brackets/bargeboard, katsuogi-chigi, curved roof/shorter chigi) and Photos p.1 (torii/front) + p.3 (side: raised floor, deep eaves, lattice gable vent, shoji, verandah posts). Render compared.
- Massing/roof 2.5: hall+verandah+shrine sequence is present, but hip and raised ventilated gable intersect as broken triangular planes, eaves do not read as curved/deep, and shrine is overscaled in height relative to hall.
- Openings/bays 3.0: regular shoji bays and steps present; verandah rhythm is largely hidden under roof edge in render and side windows are generic X-cross units, not shoji lattice.
- Features 2.5: katsuogi boxes, lintel band and vent attempted, but chigi render as long poles (detail-pass failure vs 'shorter chigi'), torii/entrance shrines absent (site features, noted), carved work not legible.
- Materials/color 2.5: pale tan walls/roof in render vs dark natural wood and shingle in photos; accent vent panel too light.
- Footprint fit 3.0: reassignment plausibility — rejecting irregular hexagon 783f26af and merged fe7550d1 for clean rectangle 99c87352 (21.6x14.2 m, 13.4 m from point) is reasoned and size-convergent for hall+shrine+verandah envelope, but 14.2 m depth is well beyond 30 ft hall + verandah, compass axis contradicts nomination east/south wording, and anchor unverified. Plausible, not verified.
Regression/detail: no prior judged round to regress from; stage-3 chigi/katsuogi additions worsen silhouette accuracy despite adding named features. Regular bays retained.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.0/3.0/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Shrine now sits below hall ridge (5.85 vs 6.7 m) with stub chigi and dark natural wood/shingle, fixing prior silhouette/material failures, but hip + raised ventilated gable still intersect as broken triangular planes with a pale gable triangle in render, eaves do not read curved/deep as in Photos, and side windows remain generic X-cross units not shoji lattice; verandah rhythm largely hidden under roof edge.
Regression check: No regression — chigi/katsuogi shrunk to proportion, colours darkened, regular shoji bays retained; roof-plane intersection defect persists, not worsened. Footprint unchanged (reassigned rectangle, compass axis vs nomination, anchor unverified), so footprint stays 3.0. Mean <3.5, hence HELD despite no category <3.
