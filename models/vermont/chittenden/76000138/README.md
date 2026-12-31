---
nrhp_ref: '76000138'
name: Carnegie Building of the Fletcher Free Library
state: vermont
county: Chittenden
city: Burlington
address: College St. and  S. Winooski Ave.
gers_id: dad12e76-b829-4775-b6d3-354d421d6e65
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Hip slate roof,
  entrance pavilion/porch, arched windows, belt trim and chimneys fix stage-3 flat-slab box, no regression;
  still held: pavilion projection and round-arch window read weakly, cresting absent, mass squat inside
  merged library outline.'
lon: -73.21031815833334
lat: 44.47685567083334
eave_height_m: 7.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000138
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Hip slate roof,
    entrance pavilion/porch, arched windows, belt trim and chimneys fix stage-3 flat-slab box, no regression;
    still held: pavilion projection and round-arch window read weakly, cresting absent, mass squat inside
    merged library outline.'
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
footprint_problem: named footprint; Carnegie block merged with later library expansion in outline, modelled
  main Carnegie mass
sculpt: sculpt.py
anchor:
  lon: -73.21031815833334
  lat: 44.47685567083334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000002733de567a4d52c07c94b65d0d3d4640eae0aafc7c4d52c01d0247020d3d4640792865ad7c4d52c079173955083d4640cdd0d3db7a4d52c013382394083d46403effe2be7a4d52c0141049e3063d464016a64aef764d52c05b8efc66073d4640ab370fcc764d52c08056aa55053d464024e70eac744d52c0aa317c9f053d4640caccbba0744d52c0e607aef2043d4640fa0ed99b734d52c05176e915053d46407da8d9a8734d52c04a5755d4053d4640089bf001704d52c015580053063d464079e008f76f4d52c074a8f0b1053d46407f72ca926f4d52c0c2a15cbf053d4640de605e36704d52c0b1cf52680f3d4640a8ffacf9714d52c0402e162b0f3d46405b0641ec714d52c0e11170630e3d46404dc2e0f5744d52c0fbad9d28093d46402fc03e3a754d52c09672631f093d4640b29e5a7d754d52c031372916093d4640d6743dd1754d52c0d57d5b0b0e3d46403f1fc07d784d52c0e12b15af0d3d4640391ad187784d52c0055e1c4b0e3d4640804d31627a4d52c040be840a0e3d46402733de567a4d52c07c94b65d0d3d4640
  bbox:
  - -73.2107536
  - 44.4767135
  - -73.2099349
  - 44.4770327
publishable: false
---

# 76000138 — Carnegie Building of the Fletcher Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Carnegie Building Fletcher Free Library, high 1-story brick Beaux-Arts/English Renaissance, hip slate roof metal cresting, projecting gabled entrance pavilion round-arch window/pedimented porch, rear stack wing, terra-cotta trim, rusticated granite foundation, brick chimneys.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen dad12e76 score 43.7, dist 12.0m, area 1423m2, named 'Fletcher Free Library'; evidence ['dist 12.0m', "name-sim 0.63 'Fletcher Free Library'"]. Rejected neighbours: 0ecc5880 (19, 21m), d8650205 (18, 22m). Anchor = footprint ring vertex-mean (-73.21031815833334, 44.47685567083334), never
the NRHP point ([-73.21034404799997, 44.477097283000035]). Identity: confident.
Footprint problem: named footprint; Carnegie block merged with later library expansion in outline, modelled main Carnegie mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 5°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   9 front bays, 5 side bays, window bands [(1.4, 5.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.8 m, roof ridge 11.6 m, overall 11.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.0/5** (massing_roof 1.5, openings_bays 2, features 1.5, materials_color 3, footprint_fit 2). Identity: confident (score 43.7, 12.0m, 1423.0m2).
Largest discrepancy: Huge low flat-slab brick box: hip slate roof/cresting, projecting gabled entrance pavilion with round-arch window/pedimented porch, terra-cotta trim and brick chimneys absent; windows sparse slits.

Stage-5 changes, addressing that discrepancy first: documented Carnegie mass inside the merged outline (was a flat-slab box): hip slate roof with cresting, projecting gabled entrance pavilion with round-arch window and pedimented porch, terra-cotta belt/trim, brick chimneys, rear stack wing. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 898528b98c99d332eb941d790957c690) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
