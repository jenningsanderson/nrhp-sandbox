---
nrhp_ref: '75000140'
name: Winterbotham Estate
state: vermont
county: Chittenden
city: Burlington
address: 163 S. Willard St.
gers_id: c2409472-e24e-4f22-b9d4-8a7402631e82
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Brick main house,
  white hip wings, cupola, 2-story porch and multiple chimneys fix stage-3 single all-red block, no regression;
  still held: wings are blank cream, windows sparse X-shards, porch/cupola coarse, estate outbuildings
  unmodelled in merged outline.'
lon: -73.20570774761904
lat: 44.4756147047619
eave_height_m: 7.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000140
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Brick main house,
    white hip wings, cupola, 2-story porch and multiple chimneys fix stage-3 single all-red block, no
    regression; still held: wings are blank cream, windows sparse X-shards, porch/cupola coarse, estate
    outbuildings unmodelled in merged outline.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2.5
footprint_problem: named 'Skiff Hall' point-in; estate house+wings merged in outline, outbuildings not
  modelled
sculpt: sculpt.py
anchor:
  lon: -73.20570774761904
  lat: 44.4756147047619
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000fc7db5592b4d52c0311fb52eda3c464002a0e5d4294d52c01f10e84cda3c4640df3c30db294d52c0fb4d72d1da3c4640e5e5fa88294d52c0e30ba4d5da3c46400344c18c294d52c0e2896a5bde3c4640a49de458284d52c0c442ad69de3c46402737e565284d52c063ec8497e03c46405673caed284d52c052afa591e03c4640506edbf7284d52c0868e1d54e23c4640a33b889d294d52c04bd2904ce23c46408bf9b9a1294d52c01b344f09e33c4640f134f4aa294d52c02033068ce43c464074e89903294d52c0f0ae6994e43c46402c222f10294d52c0d71eacb5e63c4640436f96372c4d52c019b2158fe63c46404974852d2c4d52c05546c8e5e43c4640a86219d12c4d52c01a8a3bdee43c464072ab7bbf2c4d52c033068ce4e13c4640cc6c46bc2b4d52c057804af0e13c46403db25eb12b4d52c0f9f31208e03c4640d22c1a7c2b4d52c0b732970ae03c4640fc7db5592b4d52c0311fb52eda3c4640
  bbox:
  - -73.2058604
  - 44.4754084
  - -73.2055876
  - 44.4757907
publishable: false
---

# 75000140 — Winterbotham Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Winterbotham Estate / Skiff Hall, c.1820 2.5-story brick house c.1845/1855 additions, connected carriage barn/stable and law office separate, slate/metal gable roofs, classical entry/porch, sash windows.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c2409472 score 90.0, dist 0.0m, area 551m2, named 'Skiff Hall'; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 8b55c26f (2, 38m), 53533068 (0, 273m). Anchor = footprint ring vertex-mean (-73.20570774761904, 44.4756147047619), never
the NRHP point ([-73.20573261099997, 44.475764612000035]). Identity: confident.
Footprint problem: named 'Skiff Hall' point-in; estate house+wings merged in outline, outbuildings not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 99°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 6 side bays, window bands [(1.0, 3.0), (4.2, 6.4)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.2 m, roof ridge 10.8 m, overall 10.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.2/5** (massing_roof 2, openings_bays 2.5, features 1.5, materials_color 2.5, footprint_fit 2.5). Identity: confident (score 90.0, point-in, 550.9m2).
Largest discrepancy: Single long low all-red gable block loses 2.5-story main house + white wings, cupola, 2-story porch, hip roofs and multiple chimneys; windows sparse cream, one chimney.

Stage-5 changes, addressing that discrepancy first: main brick house with two white hip-roofed wings (was one all-red block), cupola, 2-story porch, three brick chimneys, regular dark sash. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 dc7583bc8c7ca1dc40260f905c269be6) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
