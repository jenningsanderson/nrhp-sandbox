---
nrhp_ref: '71000058'
name: Castleton Medical College Building
state: vermont
county: Rutland
city: Castleton
address: South St.
gers_id: fae17ff3-fb6b-403f-a0bb-e06d72f58d29
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Glazed cupola/skylight
  turret at scale with entablature/finial, pedimented centre entry and regular sash fix the plain-solid
  cupola of stage 3; still held because bounds 17.8x14.8 m are far wider than the documented 50x30 ft
  (15.2x9.1 m) block, side fenestration is sparse, and identity is a reassigned named 'Old Chapel' footprint
  85 m from the NRHP point.
lon: -73.1779987
lat: 43.61061001666667
eave_height_m: 6.6
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000058
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Glazed cupola/skylight
    turret at scale with entablature/finial, pedimented centre entry and regular sash fix the plain-solid
    cupola of stage 3; still held because bounds 17.8x14.8 m are far wider than the documented 50x30 ft
    (15.2x9.1 m) block, side fenestration is sparse, and identity is a reassigned named 'Old Chapel' footprint
    85 m from the NRHP point.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: reassigned named footprint 'Old Chapel'; NRHP point is at original/campus location,
  named candidates rejected as other campus buildings
sculpt: sculpt.py
anchor:
  lon: -73.1779987
  lat: 43.61061001666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005a8a9a9e664b52c00e34fa2c2ace4540efa83121664b52c0c8a7114427ce4540f7fb0ffa634b52c0aa46af0628ce454003d8dbc1634b52c0da2ca8b926ce4540f1e54f65624b52c0bc6f213427ce454050ebec1a634b52c067d5e76a2bce45405a8a9a9e664b52c00e34fa2c2ace4540
  bbox:
  - -73.1781384
  - 43.6105568
  - -73.1778806
  - 43.6107
publishable: false
---

# 71000058 — Castleton Medical College Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1821 Castleton Medical College (Old Chapel): large 2-story wood timber frame, clapboard, 50x30 ft, large cupola/skylight turret for a bell; wings removed, moved c.200 yards for campus building.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen fae17ff3 score 0.0, dist 85.0m, area 212m2, named 'Old Chapel'; evidence ["reassigned named footprint 'Old Chapel' (the moved medical college building)"]. Rejected neighbours: 22893567 (15, 214m), 015bf5f2 (14, 272m), a63a469b (14, 163m). Anchor = footprint ring vertex-mean (-73.1779987, 43.61061001666667), never
the NRHP point ([-73.17812147099994, 43.610211338000056]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named footprint 'Old Chapel'; NRHP point is at original/campus location, named candidates rejected as other campus buildings.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 14°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.1, 2.9), (4.0, 5.8)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.6 m, roof ridge 9.6 m, overall 14.3 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.5/5**
(massing_roof 3, openings_bays 2,
features 2.5, materials_color 2.5,
footprint_fit 2.5). Identity: reassigned (see footprint problem) (score 0.0, 85.0m, area 212.4m2, chosen 'Old Chapel').
Footprint problem: reassigned named footprint 'Old Chapel'; NRHP point is at original/campus location, named candidates rejected as other campus buildings.
Largest discrepancy: 2-story gable block with cupola box, but large cupola/skylight turret is plain solid, fenestration sparse, small porch generic/invented-looking, clapboard not distinguished; reassigned 'Old Chapel' identity 85m from NRHP point.

Stage-5 changes, addressing that discrepancy first: Large cupola/skylight turret rebuilt at scale (glazed arch openings on all four faces, entablature band, pyramidal cap and finial), generic porch replaced in reading by a pedimented centre entry, regular five-bay front and three-bay side sash, trim corner boards and foundation band so the white clapboard Old Chapel reads; reassigned named-footprint identity remains flagged.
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
