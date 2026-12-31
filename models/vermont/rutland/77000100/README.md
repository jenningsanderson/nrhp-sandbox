---
nrhp_ref: '77000100'
name: Poultney Central School
state: vermont
county: Rutland
city: Poultney
address: Main St.
gers_id: bedb48d8-361a-43ee-ab6e-856878ed5cfb
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Centre entrance
  pavilion with round-arch/fanlight, pilasters/frieze and regular arched sash improve stage 3, but pavilion/rear-pavilion
  roofs render as triangular overlay shards on the slate hip roof, cupola does not read, and bounds 24.0x22.8
  m vs documented 72x52 ft (22.0x15.8 m) on an assumptive-nearest footprint keep it a generic hip block.
lon: -73.23458828333334
lat: 43.517748366666666
eave_height_m: 7.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000100
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Centre entrance
    pavilion with round-arch/fanlight, pilasters/frieze and regular arched sash improve stage 3, but pavilion/rear-pavilion
    roofs render as triangular overlay shards on the slate hip roof, cupola does not read, and bounds
    24.0x22.8 m vs documented 72x52 ft (22.0x15.8 m) on an assumptive-nearest footprint keep it a generic
    hip block.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive nearest (6.9m); pavilions inside footprint outline
sculpt: sculpt.py
anchor:
  lon: -73.23458828333334
  lat: 43.517748366666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003f3ca649044f52c076c4211b48c2454033e774b4054f52c07cf7223548c245406ed113e0054f52c0f5f7ad3143c24540d4e1d7fe044f52c0eabfbd2143c24540dafdcf06054f52c061f6573442c2454005e51137024f52c0ea4f2c0142c245406a09432e024f52c0ba0d0f0643c24540ff9da344014f52c0191648f542c24540ee32b21a014f52c0a6ec99ca47c2454034dcdb88024f52c0ac1f9be447c24540a521f47d024f52c0ec7eba2649c245404541953f044f52c004ef9a4649c245403f3ca649044f52c076c4211b48c24540
  bbox:
  - -73.2347336
  - 43.5176393
  - -73.2344424
  - 43.5178612
publishable: false
---

# 77000100 — Poultney Central School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Poultney Central School: rectangular 2-story brick-veneer, slate hip roof, 72x52 ft, 2-story hip-roofed entrance pavilion (36 ft) center front and rear pavilion, recessed wall panels with brick pilasters/frieze, round-arched entrance + fanlight, slate water table.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen bedb48d8 score 33.1, dist 6.9m, area 462m2; evidence ['dist 6.9m']. Rejected neighbours: b80ec42a (22, 18m), f3b215ce (22, 18m). Anchor = footprint ring vertex-mean (-73.23458828333334, 43.517748366666666), never
the NRHP point ([-73.23447285499998, 43.51790537000005]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest (6.9m); pavilions inside footprint outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 87°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 6 side bays, window bands [(1.2, 3.4), (4.8, 7.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.8 m, roof ridge 11.6 m, overall 11.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.3/5**
(massing_roof 2.5, openings_bays 2.5,
features 2, materials_color 2,
footprint_fit 2.5). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged) (score 33.1, 6.9m, area 461.6m2).
Footprint problem: assumptive nearest (6.9m); pavilions inside footprint outline.
Largest discrepancy: Hip-roof block with arched windows, but center 2-story hip-roofed entrance pavilion, round-arched entrance/fanlight, cupola/chimneys, recessed panels/pilasters/frieze absent; side porch slab generic, beige instead of brick veneer/slate.

Stage-5 changes, addressing that discrepancy first: Two-story hip-roofed entrance pavilion built at the centre front (round-arched entrance with fanlight, steps) with a matching rear pavilion, recessed-panel pilasters and frieze band across the front, cupola and brick chimneys on the slate hip roof, regular arched sash, and brick darkened against slate/trim; the generic porch slab is superseded by the pavilion.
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
