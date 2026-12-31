---
nrhp_ref: '97000024'
name: Kidder, Asahel, House
state: vermont
county: Rutland
city: Fair Haven
address: VT 22A, S of jct. with Bolger Rd.
gers_id: 32107feb-4c9e-4a7f-970f-a702468ad477
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Documented-scale
  26x32 ft pavilion with pedimented gable, full entablature, corner pilasters, shuttered 3-bay front and
  lower flanking ells with porch/pedimented entry replace the stage-3 rectangle with no fenestration regression;
  still held because ell side/end elevations are largely blank, ell proportions are inferred within the
  merged outline, and the southern footprint area is unbuilt.
lon: -73.26353991666666
lat: 43.57406683333334
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000024
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Documented-scale
    26x32 ft pavilion with pedimented gable, full entablature, corner pilasters, shuttered 3-bay front
    and lower flanking ells with porch/pedimented entry replace the stage-3 rectangle with no fenestration
    regression; still held because ell side/end elevations are largely blank, ell proportions are inferred
    within the merged outline, and the southern footprint area is unbuilt.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: ells merged in footprint; barn/garage separate
sculpt: sculpt.py
anchor:
  lon: -73.26353991666666
  lat: 43.57406683333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008a929048db5052c0a4880cab78c9454042cc2555db5052c0804a95287bc9454006668522dd5052c0df52ce177bc94540a75d4c33dd5052c0bf9d44847fc945401d5a643bdf5052c01ea67d737fc945406420cf2edf5052c037363b527dc945401669e21de05052c067bad7497dc945405e2f4d11e05052c0bb7cebc37ac94540414aecdade5052c05c74b2d47ac94540a05225cade5052c0a0ff1ebc76c945401ec2f869dc5052c0117349d576c94540ee3d5c72dc5052c00491459a78c945408a929048db5052c0a4880cab78c94540
  bbox:
  - -73.263679
  - 43.573936
  - -73.263384
  - 43.574204
publishable: false
---

# 97000024 — Kidder, Asahel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Asahel Kidder House c.1843: Greek Revival sidehall pavilion 26x32 ft 3x5 bays 2.5 stories, clapboard, slate roof, pedimented gable, full entablature, corner pilasters, flanking ells c.1870/c.1880, front porch along south ell, pedimented north-ell entry.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 32107feb score 90.0, dist 0.0m, area 408m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 03b02a4f (0, 165m), 43286464 (0, 43m). Anchor = footprint ring vertex-mean (-73.26353991666666, 43.57406683333334), never
the NRHP point ([-73.26354612899996, 43.57408451200007]). Identity: confident.
Footprint problem: ells merged in footprint; barn/garage separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 92°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.9), (4.1, 6.1)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.5/5**
(massing_roof 2.0, openings_bays 2.5,
features 2.5, materials_color 3.5,
footprint_fit 2.0). Identity: confident (point-in, score 90.0).
Footprint problem: ells merged in footprint; barn/garage separate.
Largest discrepancy: 26x32 ft Greek Revival sidehall pavilion plus flanking ells filled as one 29.5x23.3 m gable rectangle: pedimented gable, full entablature and corner pilasters absent, front modelled 5-bay instead of the 3-bay gable front, and ells/porches not partitioned, so the documented pavilion-and-ells composition is lost.

Stage-5 changes, addressing that discrepancy first: Pavilion-and-ells composition rebuilt within the merged outline: central Greek Revival pavilion (documented 26x32 ft) with pedimented gable front (ridge turned to face front), full entablature, corner pilasters, triangular attic vent and three-bay front with shutters; flanking ells as lower gabled masses with regular sash, a front porch along one ell and a pedimented entry on the other, replacing the single 29.5x23.3 m rectangle and its five-bay front.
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
