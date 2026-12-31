---
nrhp_ref: '76000146'
name: Clarendon House
state: vermont
county: Rutland
city: Clarendon Springs
address: Off VT 133
gers_id: 1671d2ca-c64d-49fc-b387-8a487a470915
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Three-story Doric-columned
  balustraded veranda wrapping three elevations, completed dormer rows and 9-bay sash behind it fix the
  thin-slab verandas of stage 3 and read well against the photo; still held because the roof remains hipped
  rather than gabled with clapboarded ends/third story and bounds 27.3x18.2 m exceed the documented 80x42
  ft (24.4x12.8 m).
lon: -73.0213589
lat: 43.54835535
eave_height_m: 9.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000146
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Three-story Doric-columned
    balustraded veranda wrapping three elevations, completed dormer rows and 9-bay sash behind it fix
    the thin-slab verandas of stage 3 and read well against the photo; still held because the roof remains
    hipped rather than gabled with clapboarded ends/third story and bounds 27.3x18.2 m exceed the documented
    80x42 ft (24.4x12.8 m).
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: footprint is main hotel block; demolished north wood wing absent
sculpt: sculpt.py
anchor:
  lon: -73.0213589
  lat: 43.54835535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002acf728f5b4152c04ebbf31f2dc64540a7bc0cb55c4152c0a3ce37fd34c6454016aefd53604152c0c8d864e833c645409ac0632e5f4152c0a249bd022cc645402acf728f5b4152c04ebbf31f2dc64540
  bbox:
  - -73.0215044
  - 43.5482181
  - -73.0212134
  - 43.5484921
publishable: false
---

# 76000146 — Clarendon House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Clarendon House hotel: large brick, gable roof, clapboarded gable ends/third story, double rows of dormers (5 east, 3 west), 80x42 ft, 9-bay front/rear, 5-bay sides, center entrances, three-story balustraded veranda across three elevations with Doric columns.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1671d2ca score 41.2, dist 28.8m, area 498m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: ceb5bf78 (0, 286m), b599f3ee (0, 253m). Anchor = footprint ring vertex-mean (-73.0213589, 43.54835535), never
the NRHP point ([-73.02124386684726, 43.54875016667093]). Identity: matched (score>=34).
Footprint problem: footprint is main hotel block; demolished north wood wing absent.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 102°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   9 front bays, 5 side bays, window bands [(1.0, 3.0), (4.2, 6.2), (7.4, 9.2)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 9.6 m, roof ridge 14.8 m, overall 14.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.5/5**
(massing_roof 2.5, openings_bays 2.5,
features 2.5, materials_color 2,
footprint_fit 3). Identity: matched (score>=34) (score 41.2, 28.8m, area 498.2m2).
Footprint problem: footprint is main hotel block; demolished north wood wing absent.
Largest discrepancy: Three veranda levels and dormers present, but roof is hipped not gabled with clapboarded ends/third story, verandas are thin slabs without Doric columns/balustrade wrapping three elevations, 9-bay front windows sparse behind, beige instead of brick.

Stage-5 changes, addressing that discrepancy first: Three-story veranda wrapped around three elevations (front plus both side returns, Doric columns and balustrade rails at every level), clapboarded third story/gable ends shown as trim panels, double dormer rows completed (five front, three rear), regular 9-bay front sash behind the veranda with centre entrance, and brick darkened with dark glazing (accent was white) against the trim veranda.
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
