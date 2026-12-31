---
nrhp_ref: '78000231'
name: First Methodist Church of Burlington
state: vermont
county: Chittenden
city: Burlington
address: S. Winooski Ave.
gers_id: 2350b60a-d464-4d8d-b206-116300eaa2f9
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Square tower with
  tall spire, clock/rose disc, dormers and arched side windows fix stage-3 needle spire, no regression;
  still held: spire is cream not slate, buttresses/grey trim absent, rose window is a half-disc, merged
  office/parsonage outline.'
lon: -73.21033663225806
lat: 44.478770922580644
eave_height_m: 10.5
total_height_m: 45.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000231
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Square tower
    with tall spire, clock/rose disc, dormers and arched side windows fix stage-3 needle spire, no regression;
    still held: spire is cream not slate, buttresses/grey trim absent, rose window is a half-disc, merged
    office/parsonage outline.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 2.5
  - 2
footprint_problem: named footprint 288m from wrong NRHP point, polygon overlap; church 64x106ft merged
  with office/parsonage in outline
sculpt: sculpt.py
anchor:
  lon: -73.21033663225806
  lat: 44.478770922580644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000200000007209d16b7d4d52c029cbb50d483d4640c501f4fb7e4d52c07c9bfeec473d4640e348b1ed7e4d52c07dcf4884463d4640a2a1da3b7e4d52c0f4476293463d46408a1af1097e4d52c0fc30e7be413d4640c3e96ee8774d52c0f0b03f3f423d4640934ec9de774d52c0976b7649413d46407c5aeac5754d52c0d3551575413d46406a3414d2754d52c0ccc0b79f423d4640bac95ea5714d52c0d854ccf7423d46402b5492d0714d52c0b23e2f26473d4640d8f91285714d52c0c47b0e2c473d4640ae916e95714d52c06a728cbf483d4640198744eb724d52c0a50007a3483d4640d7dcd1ff724d52c08c4237a04a3d46406ccd565e724d52c0da3ba3ad4a3d46402b23e472724d52c0147c2eae4c3d464031e3b732724d52c002c985144d3d4640d17bbec1724d52c0c0ed64cb4d3d4640e32bcb21734d52c0615bf56f4d3d46408a288128734d52c037f0b4464e3d4640779db23f754d52c0614150244e3d4640ca3c4dc1754d52c06d65d35b4d3d464005cbc7a4754d52c02d0cec8c4a3d464030dae385744d52c0e04092a34a3d46405326906d744d52c0a576d036483d4640e827e66a754d52c0b180ae22483d4640d0e5176f754d52c04ccfaa85483d4640ab2006ba764d52c0b1dcd26a483d46405822abb6764d52c00b84f81b483d4640c0eb33677d4d52c08849b890473d46407209d16b7d4d52c029cbb50d483d4640
  bbox:
  - -73.2108755
  - 44.4785549
  - -73.2100537
  - 44.4789513
publishable: false
---

# 78000231 — First Methodist Church of Burlington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- First Methodist Church Burlington, Romanesque Revival redstone + Isle La Motte grey trim, steep slate gable, square NW tower 147ft with clock/spire/gilded cross, 6 bays/side buttresses, rose window west front, luthern dormers, office/parsonage additions.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 2350b60a score 46.9, dist 288.0m, area 1478m2, named 'First United Methodist Church'; evidence ['polygon-overlap 1.00', "name-sim 0.68 'First United Methodist Church'"]. Rejected neighbours: 91288779 (30, 476m), 97043d0e (30, 453m). Anchor = footprint ring vertex-mean (-73.21033663225806, 44.478770922580644), never
the NRHP point ([-73.21074132702424, 44.47597136197508]). Identity: confident.
Footprint problem: named footprint 288m from wrong NRHP point, polygon overlap; church 64x106ft merged with office/parsonage in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 14°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 6 side bays, window bands [(1.4, 6.8), (8.0, 10.0)].
3. Materials/refinement: ashlar texture, wall [0.58, 0.36, 0.3], roof [0.32, 0.34, 0.38];
   eave 10.5 m, roof ridge 16.5 m, overall 44.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.1/5** (massing_roof 2, openings_bays 2, features 2, materials_color 3, footprint_fit 1.5). Identity: confident (score 46.9, 288.0m, 1477.8m2).
Largest discrepancy: Merged low mass with thin needle spire instead of square 147ft clock tower; rose window, 6 buttressed bays/side, luthern dormers and redstone/grey trim absent, windows slits.

Stage-5 changes, addressing that discrepancy first: documented church mass inside merged outline with square 147ft clock tower (was needle spire on merged slab): clock disc, belfry arches, corner buttresses, rose window, 6 buttressed arch bays/side, luthern dormers. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 d2401acd1bbdcaf2c383ac1a2aa92645) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
