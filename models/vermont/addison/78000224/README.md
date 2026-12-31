---
nrhp_ref: '78000224'
name: Hawley's Ferry House
state: vermont
county: Addison
city: Ferrisburg
address: NW of Ferrisburg on Kingsland Bay
gers_id: 6264ec8f-f264-4746-93d0-5ccd0e5e4dda
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 tower on
  pillar supports with wood-shingled third story, wrapping veranda, shutters and fanlight/sidelights fix
  the stage-3 discrepancy with no massing regression; still held because identity remains assumptive at
  35.4m (footprint fit 2.0), tower/veranda are additions outside the footprint rectangle, and plaque/entry
  detail is plain.
lon: -73.297073175
lat: 44.2410564
eave_height_m: 6.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000224
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 tower
    on pillar supports with wood-shingled third story, wrapping veranda, shutters and fanlight/sidelights
    fix the stage-3 discrepancy with no massing regression; still held because identity remains assumptive
    at 35.4m (footprint fit 2.0), tower/veranda are additions outside the footprint rectangle, and plaque/entry
    detail is plain.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: weak match flagged; tower/veranda not in footprint rectangle, modelled as additions
sculpt: sculpt.py
anchor:
  lon: -73.297073175
  lat: 44.2410564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000016ac27a9025352c01454f943d81e4640294b636a015352c037f69100da1e46407b57f3d2035352c0be29519bdd1e46401bd65416055352c09b87b8dedb1e464016ac27a9025352c01454f943d81e4640
  bbox:
  - -73.2971855
  - 44.2409749
  - -73.2969614
  - 44.2411379
publishable: false
---

# 78000224 — Hawley's Ferry House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Hawley's Ferry House c.1790: 2.5-story Panton stone/red sandstone, five bays, gabled roof on Kingsland Bay (Sec.7).
- c.1900 three-story central entry tower: stone pillar supports lower tiers, wood-shingled third story, corner projections, wooden crenellations, paired 2/2 round-arch windows, Villa Elmire plaque.
- One-story wooden veranda with shed roof around south side; paired interior end stone chimneys in gable ends; fanlight entries.

## Match decision

assumptive (nearest footprint 35.4m, 17x8.5m stone house plan converges; score 4.6 weak reassessed). Chosen 6264ec8f-f264-4746-93d0-5ccd0e5e4dda score 4.6, dist 35.4m,
area 144.1m2, Overture height 7.6, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.297073175, 44.2410564), never the NRHP point [-73.29735617599994, 44.24075405000008].
Footprint problem: weak match flagged; tower/veranda not in footprint rectangle, modelled as additions.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m/tower 12.6m; Overture height 7.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3.0,
openings_bays 2.5, features 3.0, materials_color 3.5,
footprint_fit 2.0). Identity: assumptive (nearest footprint 35.4m, score 4.6 weak reassessed).
Largest discrepancy: Tower is a solid crenellated block and veranda does not wrap southeast/southwest/half-northwest as documented; five-bay fronts are sparse with generic dark windows, no shutters, fanlight/sidelight entries or Villa Elmire plaque, and wood-shingle roof is plain dark grey.

Stage-5 changes, addressing that discrepancy first: Tower rebuilt on stone pillar supports with recessed core and wood-shingled (accent) third story under the crenellations; veranda shed roofs + columns now wrap both gable ends (SE/SW) and half the rear (NW); louvered shutters flank the five-bay front windows, fanlight arch + sidelights added at the entry, plain Villa Elmire plaque panel on the tower, roof recoloured wood-shingle brown. Identity remains assumptive (weak match) as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
