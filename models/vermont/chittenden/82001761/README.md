---
nrhp_ref: '82001761'
name: Champlain School
state: vermont
county: Chittenden
city: Burlington
address: 809 Pine St.
gers_id: c4130b7d-1898-462f-9b91-56f7d2bed3a2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Slate hip roof,
  chimneys and dense round-arch fenestration fix stage-3 flat box/corner stripes, no regression; still
  held: half the elevations blank, centre projections/rusticated basement weak, split footprint.'
lon: -73.2149583375
lat: 44.4569755
eave_height_m: 9.8
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001761
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Slate hip roof,
    chimneys and dense round-arch fenestration fix stage-3 flat box/corner stripes, no regression; still
    held: half the elevations blank, centre projections/rusticated basement weak, split footprint.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: named point-in but school split into c413+1f10 footprints; modelled main fragment mass,
  full 94x66ft block extends into adjacent footprint
sculpt: sculpt.py
anchor:
  lon: -73.2149583375
  lat: 44.4569755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003381c75cbe4d52c09ef3aed5793a4640510da084be4d52c07c2c7de8823a4640845671f4c24d52c0280010c1823a46400dde57e5c24d52c08fbd83447f3a4640d70c1588c34d52c07d80a43e7f3a464013b2987dc34d52c002f566d47c3a464031fcf1a8c24d52c03db1f3db7c3a464019a31a9bc24d52c07446efaf793a46403381c75cbe4d52c09ef3aed5793a4640
  bbox:
  - -73.2150593
  - 44.4568386
  - -73.2147438
  - 44.45712
publishable: false
---

# 82001761 — Champlain School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Champlain School, 94x66ft 2-story + raised basement red brick Richardsonian Romanesque, slate hip roof, round-arch fenestration 16 bays front/13 rear/10 ends, center projections, rusticated basement, sandstone trim.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c4130b7d score 108.6, dist 0.0m, area 679m2, named 'Champlain School Apartments'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.74 'Champlain School Apartments'"]. Rejected neighbours: 1f103a33 (48, 11m), 94856ad5 (19, 110m). Anchor = footprint ring vertex-mean (-73.2149583375, 44.4569755), never
the NRHP point ([-73.21497974599998, 44.457004003000065]). Identity: confident.
Footprint problem: named point-in but school split into c413+1f10 footprints; modelled main fragment mass, full 94x66ft block extends into adjacent footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 91°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   16 front bays, 10 side bays, window bands [(0.7, 2.4), (3.4, 6.2), (7.2, 9.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 9.8 m, roof ridge 13.8 m, overall 13.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.3/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 3.5, footprint_fit 2.5). Identity: confident (score 108.6, point-in, 678.6m2).
Largest discrepancy: Flat-roof brick box with cream dripping-stripe windows concentrated at one corner: slate hip roof, chimneys, round-arch 16/13/10-bay fenestration, center projections and rusticated basement absent.

Stage-5 changes, addressing that discrepancy first: documented 94x66ft block (was flat box with corner stripes): slate hip roof, chimneys, round-arch 16/10-bay fenestration on all sides, centre projection, rusticated basement. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 3c8e4462375cf91ff91d31cd9c932138) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
