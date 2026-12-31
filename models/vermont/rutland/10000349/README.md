---
nrhp_ref: '10000349'
name: St. Stanislaus Kostka School and Convent House
state: vermont
county: Rutland
city: West Rutland
address: 95 & 113 Barnes St
gers_id: 6c58d347-d915-4332-a6bc-a8bddc8e3f21
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Entrance pavilion/steps,
  marble quoins/bands and partitioned rear ell improve stage 3, but the 22.4x18.1 m flat slab still does
  not read as a 9x1-bay Neo-Classical front with 8x2 T-plan ell; visible side elevation is nearly blank
  with two sparse windows and the 9-bay rhythm is confined to the narrow front edge.
lon: -73.05181298333333
lat: 43.59838753333333
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000349
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Entrance pavilion/steps,
    marble quoins/bands and partitioned rear ell improve stage 3, but the 22.4x18.1 m flat slab still
    does not read as a 9x1-bay Neo-Classical front with 8x2 T-plan ell; visible side elevation is nearly
    blank with two sparse windows and the 9-bay rhythm is confined to the narrow front edge.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: matched footprint is the school only; convent house (113 Barnes) separate and not modelled
sculpt: sculpt.py
anchor:
  lon: -73.05181298333333
  lat: 43.59838753333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006127abd84e4352c02a32df6696cc45406d3425fe4d4352c0703491e398cc4540716f230a524352c0e03f27ce9bcc45400b5cc3b1534352c0a162410697cc4540a7ca9cd3514352c0428e52ae95cc454036711706514352c03b6986f997cc45406127abd84e4352c02a32df6696cc4540
  bbox:
  - -73.0519833
  - 43.5983179
  - -73.0516353
  - 43.5985048
publishable: false
---

# 10000349 — St. Stanislaus Kostka School and Convent House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1924 one-story 9x1-bay Neo-Classical brick school, flat roof, 8x2-bay rear ell forming T, brick quoins, marble lintels/sills, centered entrance pavilion up marble steps, high rusticated marble foundation; c.1850 convent house adjacent NE is a separate footprint, not modelled.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 6c58d347 score 36.8, dist 3.2m, area 300m2; evidence ['dist 3.2m']. Rejected neighbours: 8493b3bf (32, 8m), a8dd20ed (11, 29m). Anchor = footprint ring vertex-mean (-73.05181298333333, 43.59838753333333), never
the NRHP point ([-73.05181410299997, 43.598333170000046]). Identity: matched (score>=34).
Footprint problem: matched footprint is the school only; convent house (113 Barnes) separate and not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 154°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   9 front bays, 3 side bays, window bands [(1.6, 4.2)].
3. Materials/refinement: brick texture, wall [0.52, 0.27, 0.21], roof [0.25, 0.25, 0.27];
   eave 5.2 m, roof ridge 6.0 m, overall 6.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.3/5**
(massing_roof 2.5, openings_bays 2,
features 2, materials_color 2,
footprint_fit 3). Identity: matched (score>=34) (score 36.8, 3.2m, area 299.5m2).
Footprint problem: matched footprint is the school only; convent house (113 Barnes) separate and not modelled.
Largest discrepancy: Flat-roof block only: 9x1-bay Neo-Classical front, centered entrance pavilion up marble steps, quoins/marble trim and 8x2 rear-ell T-plan do not read; one elevation nearly blank, windows sparse, beige instead of brick/marble.

Stage-5 changes, addressing that discrepancy first: Neo-Classical 9-bay front restored: regular tall sash across nine bays with marble lintel strips, centred projecting entrance pavilion with cornice, arched door and marble steps, segmented marble quoins at the front corners, marble water table/belt bands, and the 8x2 rear ell partitioned with its own lower roof so the T-plan reads; glazing darkened (accent was marble-white) and brick darkened against marble trim.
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
