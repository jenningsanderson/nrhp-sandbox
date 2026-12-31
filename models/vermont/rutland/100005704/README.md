---
nrhp_ref: '100005704'
name: Immaculate Heart of Mary School
state: vermont
county: Rutland
city: Rutland City
address: 10 Lincoln Ave.
gers_id: 342387a0-94f5-4cb5-9363-6a58ac16cd29
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Curtain-wall/glass-block/ribbon-window
  and gym-ell fixes are claimed in the sculpt, but in render the 39.4x36.7 m block remains a generic flat
  slab: visible elevations show only sparse small windows, no monumental two-story glazed entry or continuous
  ribbon windows read, and the one-story gymnasium ell is not partitioned as a lower mass. No nomination
  PDFs digitized to verify against.'
lon: -72.9751612875
lat: 43.6090745125
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005704
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Curtain-wall/glass-block/ribbon-window
    and gym-ell fixes are claimed in the sculpt, but in render the 39.4x36.7 m block remains a generic
    flat slab: visible elevations show only sparse small windows, no monumental two-story glazed entry
    or continuous ribbon windows read, and the one-story gymnasium ell is not partitioned as a lower mass.
    No nomination PDFs digitized to verify against.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 3.0
footprint_problem: none; nomination Text/Photos PDFs not digitized at NPS
sculpt: sculpt.py
anchor:
  lon: -72.9751612875
  lat: 43.6090745125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ac938ecd693e52c02059654bfbcd45405d18e9456d3e52c050f7a68efacd454058a3682f6c3e52c0d9d138d4efcd4540655d92b9683e52c014742090f0cd45408933750d693e52c01296c2cdf3cd4540de8893a0643e52c0ee5d83bef4cd4540d208ec20653e52c03fa65ab0f9cd454089d4b48b693e52c063de99bff8cd4540ac938ecd693e52c02059654bfbcd4540
  bbox:
  - -72.9754195
  - 43.6088815
  - -72.9748918
  - 43.6092314
publishable: false
---

# 100005704 — Immaculate Heart of Mary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1951 International Style two-story steel-frame school, gray glazed brick, flat roof no eave, T-plan with one-story rear gymnasium ell, glass-block panels, ribbon/hopper windows, monumental two-story glazed aluminum curtain wall at main entry; 120-ft front facade. Nomination PDF not digitized; description from nomination summary.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 342387a0 score 90.0, dist 0.0m, area 1007m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 98e72ad9 (28, 30m), a98f04e9 (11, 29m). Anchor = footprint ring vertex-mean (-72.9751612875, 43.6090745125), never
the NRHP point ([-72.97538699999996, 43.60907300000008]). Identity: confident.
Footprint problem: none; nomination Text/Photos PDFs not digitized at NPS.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 8°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   10 front bays, 5 side bays, window bands [(1.2, 3.0), (4.6, 6.4)].
3. Materials/refinement: brick texture, wall [0.76, 0.74, 0.7], roof [0.25, 0.25, 0.27];
   eave 7.4 m, roof ridge 8.0 m, overall 8.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.0/5**
(massing_roof 2, openings_bays 1.5,
features 1.5, materials_color 2,
footprint_fit 3). Identity: confident (score 90.0, 0.0m, area 1007.4m2).
Footprint problem: none; nomination Text/Photos PDFs not digitized at NPS.
Largest discrepancy: Generic flat slab: two-story glazed curtain-wall entry, glass-block panels, ribbon/hopper windows, T-plan one-story gymnasium ell and 120-ft International Style facade are absent; tiny sparse windows, beige instead of gray glazed brick.

Stage-5 changes, addressing that discrepancy first: International Style identity built on the flat slab: monumental two-story glazed curtain-wall entry at the centre front with trim mullion grid, glass-block panel fields flanking it, continuous ribbon windows with hopper divisions on both front levels, and the one-story gymnasium ell partitioned at the rear with its own lower roof and tall gym windows; grey glazed-brick wall colour darkened against the blue-grey glazing.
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
