---
nrhp_ref: '80004501'
name: Bentley, Wilson Alwyn "Snowflake", House
state: vermont
county: Chittenden
city: Jerico
address: SE of Jerico on Nashville Rd.
gers_id: a22e804e-c05e-40de-ba73-95c478266d98
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Main gable-front
  block with two wings, porch and rear studio mass fix stage-3 main-block-only, no regression; still held:
  walls largely blank, polygonal bay/wall dormers do not read, green foundation stripe, split-footprint
  identity.'
lon: -72.93266693333334
lat: 44.44995566666666
eave_height_m: 6.6
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004501
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Main gable-front
    block with two wings, porch and rear studio mass fix stage-3 main-block-only, no regression; still
    held: walls largely blank, polygonal bay/wall dormers do not read, green foundation stripe, split-footprint
    identity.'
  sculptor_agent: chittenden-sculptor-2026-12-30
  judge_agent: independent judge-chittenden-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2
  - 2.5
  - 3
  - 2.5
footprint_problem: assumptive nearest at published coordinates south side Nashville Rd; house split into
  a22e+4c50 footprints, modelled main fragment, wings/studio partly in adjacent fragment
sculpt: sculpt.py
anchor:
  lon: -72.93266693333334
  lat: 44.44995566666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f965d58cb13b52c08f9b2b9496394640a66a16c3b03b52c03093f2a496394640acff7398af3b52c00c4746bd96394640d0903bb6af3b52c01c30fe6c9a394640e75608abb13b52c09f84e3439a394640465f419ab13b52c094c8f43a98394640f965d58cb13b52c08f9b2b9496394640
  bbox:
  - -72.932719
  - 44.4499078
  - -72.9325925
  - 44.4500252
publishable: false
---

# 80004501 — Bentley, Wilson Alwyn "Snowflake", House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). **Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence

- Bentley 'Snowflake' House, 2.5-story gable-front main block 3 bays + two 1.5-story gabled wings, clapboard, asphalt shingle roof, granite foundation, polygonal bay east, wall dormers, rear studio addition, garage NW separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen a22e804e score 0.0, dist 0.0m, area 119m2; evidence ['assumptive nearest at published coordinates south side Nashville Rd; house split into a22e+4c50 footprints, modelled main fragment, wings/studio partly in adjacent fragment']. Rejected neighbours: 5609f29b (0, 173m), 5b68b853 (0, 198m), 464a7215 (0, 143m). Anchor = footprint ring vertex-mean (-72.93266693333334, 44.44995566666666), never
the NRHP point ([-72.93215256299999, 44.450345206000065]). Identity: reassigned (see footprint problem).
Footprint problem: assumptive nearest at published coordinates south side Nashville Rd; house split into a22e+4c50 footprints, modelled main fragment, wings/studio partly in adjacent fragment.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 93°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.6 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.5/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 3.5, footprint_fit 2.5). Identity: reassigned (score 0.0, 119.0m2).
Largest discrepancy: Main gable-front block only: two 1.5-story wings, rear studio, porch and polygonal bay absent; windows irregular green triangles, chimney green.

Stage-5 changes, addressing that discrepancy first: two 1.5-story wings, rear studio, porch and polygonal bay added (was main block only); regular dark-green sash, chimney no longer green. Dark glass accent with light trim frames throughout (regular sash, no cream/triangle windows).

Regression/detail pass vs stage 3: documented bay rhythm retained; no unevidenced complexity beyond the judge discrepancy and evidence above. `candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 85c9938ac0beeea60b496504cb14739e) after a no-arg run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status held.**
