---
nrhp_ref: '85001583'
name: St. Bernard Church and Cemetery
state: west-virginia
county: lewis
city: Camden
address: Cty. Rds. 20/6 & 17/2
gers_id: c18b6796-bf93-49b6-bb38-a73f38c29f2e
overture_version: 2
status: finished
held_reason: null
lon: -80.592850425
lat: 38.9931028
eave_height_m: 5.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001583
anchor:
  lon: -80.592850425
  lat: 38.9931028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1a673eaef2554c05419c6dd207f434024777d8bf32554c0853309281e7f4340130f289bf22554c09377691e1b7f43407a9e89faee2554c0625d26d41d7f4340c1a673eaef2554c05419c6dd207f4340
  bbox:
  - -80.5929898
  - 38.9930151
  - -80.5927111
  - 38.9931905
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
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

# 85001583 — St. Bernard Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

St Bernard Church 1909-10, rectangular gable-roofed one-story frame church, two-story entrance/bell tower with three tiers and enclosed louvered belfry, ten pointed-arch stained-glass windows, cove siding, wide corner boards, scroll brackets at shallow eaves, round stained-glass window in rear gable, partial return cornices, quarry-face sandstone foundation. Photos: white church, 5 Gothic windows per side, square tower with pyramidal cap and cross at front end.


## Match decision

Name-sim 0.67 dist 17.4 m score 39.3, 241.6 m2 21.3x11.4 m (large one-room church; footprint may include tower/porch zone); accepted on name convergence, size flagged.
Anchor = footprint ring vertex-mean (-80.592850425, 38.9931028),
never the NRHP point [-80.59255450199998, 38.99308677400006]. Footprint 241.6 m2,
dist 17.4 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Saint Bernards Church. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 11.0 m from nomination
description + photo proportion; Overture height 4.202065467834473 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.50 HELD, footprint fit 2.5 too-big, pending re-judge): oversize 21.3x11.4 m footprint no longer filled -- nave re-rooted to documented/photo proportion (14.0x8.4 m nave + 3.0 m tower centred in trace, excess flagged here, anchor unchanged and inside nave). Three tower tiers with enclosed louvered belfry, scroll brackets on both eaves, wide corner boards, partial return cornices at rear gable. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 85001583 St. Bernard Church

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-85001583.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | One-storey gabled nave with front bell tower, pyramidal cap and cross; tower tiers/belfry compressed and nave over-long. |
| Openings/bays | 4.0 | Five pointed-arch stained-glass windows per side, tower Gothic door/window and round rear-gable window match evidence. |
| Features | 3.5 | Cross, brackets, bands and steps present; louvered belfry, scroll brackets on both eaves, corner boards and return cornices token/one-sided. |
| Materials/color | 4.0 | White cove siding, dark roof and green stained glass read well; sandstone foundation pale. |
| Footprint fit | 2.5 | 241.6 m2, 21.3x11.4 m, dist 17.4 m name-convergent; footprint too big for one-room church, likely includes tower/porch zone, inflating nave length. |

Final scores: 3.5/4.0/3.5/4.0/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Oversize footprint stretches the nave well beyond the photographed church, despite correct Gothic rhythm and tower.
Specific fix instructions:
- Rematch/shrink to true church plan or model nave to photo proportion within footprint and flag excess; do not fill 21.3 m length.
- Add three tower tiers with enclosed louvered belfry, scroll brackets both eaves, wide corner boards and partial return cornices.
- Regression/detail: five-bay Gothic rhythm regular, cross silhouette correct, no spire/statue error, no dormers/chimneys.

footprintProblem: too-big

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against nomination sheet. Fixes land: oversize 21.3x11.4 m trace no longer filled (14.0x8.4 m nave plus 3.0 m tower centred, excess flagged, anchor inside nave), three tower tiers with louvered belfry, scroll brackets on the rendered eave, wide corner boards and return-cornice token at rear. Regression/detail: five pointed-arch green windows keep regular Gothic rhythm, cross silhouette correct, no spire/statue or dormer error; window heads triangulate into notched artifacts and nave still reads long. Footprint problem honestly remains too-big, so fit is capped despite not filling it.
Final scores: 3.5/4.0/3.5/4.0/3.0 = 3.60
Verdict: PASS
Largest discrepancy: The footprint trace is still too big for the church, even though the model now sits at photo proportion within it.
footprintProblem: too-big
