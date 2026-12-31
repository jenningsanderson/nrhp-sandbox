---
nrhp_ref: '82001705'
name: Proctor-Clement House
state: vermont
county: Rutland
city: Rutland
address: Field Ave.
gers_id: cb720780-fa2f-4457-bbae-4dbce15cb63a
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Bracketed entablature/dentils,
  belvedere arch windows and narrower shuttered sash improve identity with no bay regression, but the
  compact 3x2-bay Italianate cube is still modelled as a 28.1x17.4 m hip-roofed rectangle with ell/garage
  merged at full height; partition strips do not restore the documented massing.
lon: -72.98576267391304
lat: 43.62668383478261
eave_height_m: 6.8
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001705
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Bracketed entablature/dentils,
    belvedere arch windows and narrower shuttered sash improve identity with no bay regression, but the
    compact 3x2-bay Italianate cube is still modelled as a 28.1x17.4 m hip-roofed rectangle with ell/garage
    merged at full height; partition strips do not restore the documented massing.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: ell/garage merged in footprint; detached barn separate
sculpt: sculpt.py
anchor:
  lon: -72.98576267391304
  lat: 43.62668383478261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000004d47a57d183f52c05b30a7ba36d04540354d8ef1173f52c0fc276ecb36d04540e82510c0173f52c063e5e14e33d04540a72215c6163f52c0bc163e6c33d04540f40478c1163f52c06fc1ad1633d04540f5f00ae9153f52c0e034d82f33d04540134fd1ec153f52c0b6114f7633d04540d850c5e8143f52c039c2589533d045408497851b153f52c0d837e62b37d04540a7e095c9153f52c0e441c41737d0454048d85cda153f52c01969f34938d045405ae729bc153f52c06c674e4d38d04540e9a111c7153f52c024873e0e39d04540d79244e5153f52c0d188e30a39d0454048ef65ec153f52c05ac8128c39d04540ddae3ced153f52c0a7c17e9939d0454042018008163f52c0594c11853bd045405338279b173f52c0ca6317563bd045403bc8467b173f52c036c41d1439d045401101e209183f52c02a8c2d0439d0454006c9f1f9173f52c0c0db72e437d04540c4edd0b0183f52c037267acf37d04540b8b5e0a0183f52c008324cb736d045404d47a57d183f52c05b30a7ba36d04540
  bbox:
  - -72.985882
  - 43.6265591
  - -72.9856512
  - 43.6268164
publishable: false
---

# 82001705 — Proctor-Clement House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Proctor-Clement House: 2-story 3x2-bay Italianate wood-frame, clapboard, hipped roof, central belvedere, bracketed entablature/dentils, flat-roofed entrance porch on chamfered posts, 2/2 windows louvered shutters, rectangular bay windows, rear kitchen ell + garage.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen cb720780 score 39.8, dist 0.2m, area 326m2; evidence ['dist 0.2m']. Rejected neighbours: d3791627 (3, 37m), 2181ef28 (0, 94m). Anchor = footprint ring vertex-mean (-72.98576267391304, 43.62668383478261), never
the NRHP point ([-72.98587485599995, 43.62670510300006]). Identity: matched (score>=34).
Footprint problem: ell/garage merged in footprint; detached barn separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 95°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 2 side bays, window bands [(1.0, 3.0), (4.2, 6.2)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 9.8 m, overall 13.7 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.7/5**
(massing_roof 2.5, openings_bays 2.5,
features 3.0, materials_color 3.5,
footprint_fit 2.0). Identity: matched (score 39.8, 0.2m).
Footprint problem: ell/garage merged in footprint; detached barn separate.
Largest discrepancy: Compact 3x2-bay Italianate cube modelled as a 28.1x17.4 m hip-roofed rectangle because ell/garage are merged into the bounds; belvedere, porch and bay window are present but bracketed entablature/dentils are only a plain band and windows are oversize slabs vs 2/2 sash with louvered shutters.

Stage-5 changes, addressing that discrepancy first: Italianate cube partitioned from the merged ell/garage outline: front/rear fenestration confined to the central 3-bay main block, partition strips at both ends; bracketed entablature with dentil brackets and double trim band on all elevations, belvedere arch windows on all sides with trim cornice, and regular narrower 2/2 sash with louvered shutters on front and sides.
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
