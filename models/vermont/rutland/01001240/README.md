---
nrhp_ref: '01001240'
name: Chaffee--Moloney Houses
state: vermont
county: Rutland
city: Rutland
address: 194 & 196-98 Columbian Ave.
gers_id: e4ff5d32-0738-4268-a2c3-1717dde12598
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cross-gables, limestone
  first story/marble band and twin porches improve stage 3, but both houses still fill one 27.4x21.9 m
  hipped merged block; cross-gables read as small dormer-like overlays, porches are thin slabs and front
  sash is sparse, so the two-house Queen Anne partition does not read at footprint scale.
lon: -72.99183126363636
lat: 43.60766289090909
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001240
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cross-gables,
    limestone first story/marble band and twin porches improve stage 3, but both houses still fill one
    27.4x21.9 m hipped merged block; cross-gables read as small dormer-like overlays, porches are thin
    slabs and front sash is sparse, so the two-house Queen Anne partition does not read at footprint scale.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: single merged footprint covers both houses + connecting hallway; internal two-house
  partition inferred
sculpt: sculpt.py
anchor:
  lon: -72.99183126363636
  lat: 43.60766289090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000138e6a227d3f52c08d8d8a49c9cd454049319b5b7c3f52c001a3cb9bc3cd4540c7139c557a3f52c00c170335c6cd4540fd570c0d7a3f52c000694991c6cd4540d496df0e793f52c078b988efc4cd4540b1dd3d40773f52c082d19b40c7cd4540d423b2b4783f52c02d6bac0ecacd4540b6662b2f793f52c07579ce71c9cd4540bcf55091793f52c01629de12cacd4540d3799e897a3f52c0bd87f0d4c8cd45401ab09a9d7b3f52c0da249a9bcacd4540138e6a227d3f52c08d8d8a49c9cd4540
  bbox:
  - -72.9920126
  - 43.607532
  - -72.9916535
  - 43.6077456
publishable: false
---

# 01001240 — Chaffee--Moloney Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Two 1885 Queen Anne brick houses (194 and 196-98 Columbian Ave) joined by a 2-story brick enclosed hallway; 2.5-story, cross-gable slate roofs, rusticated limestone first story/stringcourse, marble foundation, side/rear ells.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e4ff5d32 score 36.2, dist 3.8m, area 372m2; evidence ['dist 3.8m']. Rejected neighbours: dd473803 (18, 22m), bf0364ff (3, 37m). Anchor = footprint ring vertex-mean (-72.99183126363636, 43.60766289090909), never
the NRHP point ([-72.99178041999994, 43.60754089500006]). Identity: matched (score>=34).
Footprint problem: single merged footprint covers both houses + connecting hallway; internal two-house partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 15°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 4 side bays, window bands [(1.0, 2.8), (4.0, 5.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.2 m, roof ridge 10.6 m, overall 10.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.1/5**
(massing_roof 2, openings_bays 2,
features 2, materials_color 2,
footprint_fit 2.5). Identity: matched (score>=34) (score 36.2, 3.8m, area 372.2m2).
Footprint problem: single merged footprint covers both houses + connecting hallway; internal two-house partition inferred.
Largest discrepancy: Single merged hipped-roof block instead of two 2.5-story cross-gable Queen Anne brick houses joined by enclosed hallway; front porch is a small slab, windows sparse/irregular, beige walls lose brick, limestone first story and marble foundation.

Stage-5 changes, addressing that discrepancy first: Two-house partition restored inside the merged footprint: a trim hallway partition at the centre, a cross-gable slate roof over each house's front half, rusticated-limestone first story (trim panel + stringcourse) over a marble foundation band, two separate entry porches with doors at the quarter points (replacing the single central slab porch reading), and regular sash (three bays per house, two levels, with arch windows in the cross gables); brick wall colour darkened so the brick texture reads against limestone/marble trim.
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
