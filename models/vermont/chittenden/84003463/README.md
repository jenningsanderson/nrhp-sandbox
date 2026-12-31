---
nrhp_ref: '84003463'
name: Huntington Lower Village Church
state: vermont
county: Chittenden
city: Huntington
address: Huntington Lower Village Church
gers_id: fff1be87-6c99-4235-96d1-851016258801
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; White gable-front
  church with tiered steeple/dome and pilaster strips fix stage-3 roof spike, no regression; still held:
  steeple undersized vs photo, pediment diamond/entablature absent, tall side windows sparse green slits,
  assumptive merged footprint.'
lon: -72.9879869375
lat: 44.3265217
eave_height_m: 6.4
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003463
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; White gable-front
    church with tiered steeple/dome and pilaster strips fix stage-3 roof spike, no regression; still held:
    steeple undersized vs photo, pediment diamond/entablature absent, tall side windows sparse green slits,
    assumptive merged footprint.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2
  - 2.5
  - 3.5
  - 2.5
footprint_problem: assumptive named 'Huntington Public Library' 45m; footprint 422m2 merged/larger than
  40x70ft church, modelled church mass+tower within outline
sculpt: sculpt.py
anchor:
  lon: -72.9879869375
  lat: 44.3265217
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001980fc5b383f52c037a5619dcf294640aba3f4963c3f52c0d2890453cd294640ff5c34643c3f52c044e9c193cc294640abb7616f3d3f52c0af71a202cc294640760360973c3f52c06a8995d1c8294640c48c3a843b3f52c052ff0f66c9294640653fe65e3b3f52c010864bd8c82946400dd87a2b373f52c0f723a01dcb2946401980fc5b383f52c037a5619dcf294640
  bbox:
  - -72.9881247
  - 44.326441
  - -72.9877423
  - 44.3266484
publishable: false
---

# 84003463 — Huntington Lower Village Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Huntington Lower Village Church, white Greek Revival gable-front wood church 40x70ft 1-story c.50ft to peak, slate/asphalt gable roof, pilasters/entablature, central double door, tall narrow windows 4/side, pediment diamond/star/1870, 3-stage steeple octagonal dome.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen fff1be87 score 13.4, dist 44.6m, area 422m2, named 'Huntington Public Library'; evidence ["name-sim 0.54 'Huntington Public Library'"]. Rejected neighbours: 26b97ac2 (0, 297m), 028c7f6f (0, 267m). Anchor = footprint ring vertex-mean (-72.9879869375, 44.3265217), never
the NRHP point ([-72.98867926799994, 44.32648759600005]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive named 'Huntington Public Library' 45m; footprint 422m2 merged/larger than 40x70ft church, modelled church mass+tower within outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 21°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.4, 5.6)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.4 m, roof ridge 15.2 m, overall 18.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.4/5** (massing_roof 2.5, openings_bays 2, features 1.5, materials_color 3.5, footprint_fit 2.5). Identity: assumptive-nearest (score 13.4, 44.6m, 421.6m2).
Largest discrepancy: White gable-front church mass reads, but 3-stage steeple/octagonal dome is a tiny roof spike; pilasters/entablature, pediment diamond and tall narrow 4-per-side windows absent/slits.

Stage-5 changes, addressing that discrepancy first: documented 40x70ft church inside merged outline: 3-stage steeple with octagonal dome (was roof spike), front pilasters/entablature, pediment disc, tall narrow dark windows 4/side. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 c9f4e00f72980e147afb52186df6cea2) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
