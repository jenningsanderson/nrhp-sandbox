---
nrhp_ref: '82001762'
name: Jonesville Academy
state: vermont
county: Chittenden
city: Jonesville
address: S of Jonesville at Cochran and Waterbury Rds.
gers_id: c79ff5d8-762b-42d8-a8a1-181c012be054
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Engaged entrance
  tower with pyramidal roof/spire and blue trim fix stage-3 roof spike, no regression; still held: blue
  trim overdone on foundation/windows, paired brackets absent, windows X-shards, assumptive match.'
lon: -72.9382201
lat: 44.38133875
eave_height_m: 6.8
total_height_m: 14.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001762
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Engaged entrance
    tower with pyramidal roof/spire and blue trim fix stage-3 roof spike, no regression; still held: blue
    trim overdone on foundation/windows, paired brackets absent, windows X-shards, assumptive match.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3
  - 3
footprint_problem: assumptive nearest 12m
sculpt: sculpt.py
anchor:
  lon: -72.9382201
  lat: 44.38133875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a0b250210d3c52c0fa804067d2304640889bf80f0e3c52c0371b2b31cf304640e9256b790a3c52c07f2f8507cd304640197f9186093c52c072193735d0304640a0b250210d3c52c0fa804067d2304640
  bbox:
  - -72.9383583
  - 44.381257
  - -72.9380814
  - 44.381421
publishable: false
---

# 82001762 — Jonesville Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- c.1868 Jonesville Academy, Italianate wood clapboard 35x56ft 2-story, gable slate roof, engaged center entrance tower west front pyramidal roof/spire, paired brackets, white with blue trim, stone foundation.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c79ff5d8 score 28.0, dist 12.0m, area 223m2; evidence ['dist 12.0m']. Rejected neighbours: 92341f0f (12, 28m), d3e53672 (6, 34m). Anchor = footprint ring vertex-mean (-72.9382201, 44.38133875), never
the NRHP point ([-72.93847094099993, 44.38140944600008]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 12m.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 157°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.4 m, overall 13.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.5/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 3, footprint_fit 3). Identity: assumptive-nearest (score 28.0, 12.0m, 223.3m2).
Largest discrepancy: Cream gable block, engaged entrance tower reduced to a roof spike at one end; windows sparse blue triangles, paired brackets absent, blue trim rendered as foundation stripe.

Stage-5 changes, addressing that discrepancy first: engaged entrance tower with pyramidal roof/spire (was roof spike), paired eave brackets, blue trim band (was foundation stripe), regular dark-blue sash. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 6294fdeeaaf641075cad6a4282fac98e) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
