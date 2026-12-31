---
nrhp_ref: '100012621'
name: Justsuitsus
state: vermont
county: Rutland
city: Castleton
address: 208 Mason Point Road
gers_id: 14d8845e-b88c-4a9f-874c-e857b65729d8
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Partitioned ell,
  columned lake porch with rail/lower roof, stone foundation and filled sash improve stage 3, but the
  oversize hipped roof still overwhelms the 1.5-story ell cottage within 20.1x16.0 m bounds, side elevation
  remains near-blank, and porch side/identity remain inferred (38.4 m from NRHP point).
lon: -73.20586444
lat: 43.64280472
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012621
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Partitioned ell,
    columned lake porch with rail/lower roof, stone foundation and filled sash improve stage 3, but the
    oversize hipped roof still overwhelms the 1.5-story ell cottage within 20.1x16.0 m bounds, side elevation
    remains near-blank, and porch side/identity remain inferred (38.4 m from NRHP point).
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: 'assumptive: footprint inside NRHP polygon, NRHP point 38m east; porch side inferred
  toward lake (west)'
sculpt: sculpt.py
anchor:
  lon: -73.20586444
  lat: 43.64280472
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000001d990242d4d52c0395e81e849d24540cb4c69fd2d4d52c0ce4b6a0d4ad245406b5b39202e4d52c052a6875748d245403c084b862d4d52c0e1325d3e48d245401e1db2dc2d4d52c0604c440944d24540197a1fa22c4d52c0c0266bd443d24540a8efeb762c4d52c02a19a5f045d2454025a13e132b4d52c0e2f615b545d24540cc41d0d12a4d52c0931f4ce548d24540b91226312d4d52c0816ca34b49d2454001d990242d4d52c0395e81e849d24540
  bbox:
  - -73.2059403
  - 43.642695
  - -73.2057385
  - 43.6428849
publishable: false
---

# 100012621 — Justsuitsus

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- c.1886 lakeside cottage: 1.5-story ell-shaped wood-frame, clapboard, broad covered porch facing Lake Bomoseen, double-hung windows, stone foundation, imitation slate roof. Nomination PDF not digitized; description from Vermont nomination draft summary.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 14d8845e score 31.6, dist 38.4m, area 205m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: f0e02a6c (0, 267m), 7a54b9e6 (0, 244m). Anchor = footprint ring vertex-mean (-73.20586444, 43.64280472), never
the NRHP point ([-73.20528046671508, 43.642719800479036]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive: footprint inside NRHP polygon, NRHP point 38m east; porch side inferred toward lake (west).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 83°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.38, 0.4, 0.42];
   eave 4.2 m, roof ridge 7.2 m, overall 7.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.4/5**
(massing_roof 2.5, openings_bays 2,
features 2.5, materials_color 2.5,
footprint_fit 2.5). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged) (score 31.6, 38.4m, area 205.0m2).
Footprint problem: assumptive: footprint inside NRHP polygon, NRHP point 38m east; porch side inferred toward lake (west).
Largest discrepancy: Porch and dormers present, but oversize hipped roof overwhelms 1.5-story ell-shaped cottage, side wall nearly blank, broad lake porch generic; clapboard/stone foundation/imitation slate not distinguished, porch side inferred.

Stage-5 changes, addressing that discrepancy first: Ell-shaped cottage partitioned (lower ell wing with its own gable roof and trim partition), broad lake porch given emphasised columns, rail and a lower porch roof breaking the oversize main roof, stone-foundation band, regular front sash behind the porch and filled side elevations; clapboard/imitation-slate colours separated. Porch side remains inferred toward the lake, as flagged.
Generic fenestration regression also fixed where present: documented
front/side bay counts restored (they were swapped on E/W fronts), a single
centre door instead of twin generic doors on even-bay fronts, and regular
narrower sash. Clean final `sculpt.py` (no stage parameter, no superseded
geometry); `candidate.gltf` == `rounds/stage-5.gltf`, package rebuilt with
`build-sculpting-package`. Regression/detail pass vs stage 3: rendered
stage-5 candidate compared with the stage-3 render and nomination
text/photos; overlay roofs that produced a jumbled silhouette were removed
where they appeared, no unevidenced signature detail added, regular
window/bay rhythm retained. **Verdict pending independent re-judge;
stage-3 scores above kept, no new score claimed, status remains held.**
Full judge record in `JUDGE.md`.
