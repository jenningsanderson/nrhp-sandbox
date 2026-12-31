---
nrhp_ref: '07000161'
name: West Haven Baptist Church
state: vermont
county: Rutland
city: West Haven
address: 48 Book Rd.
gers_id: 274cd51c-051a-437c-882d-592ba6673fcf
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pedimented pavilion,
  double doors flanked by overscale pointed-arch windows, three tall side windows and arched belfry openings
  fix the blank-tower stage-3 discrepancy with no regression; still held just below the bar because bounds
  are 18.0x11.5 m vs documented 34.5x46.5 ft (10.5x14.2 m) and the pyramidal tower cap/pavilion read small
  and plain.
lon: -73.3475079
lat: 43.650561800000006
eave_height_m: 4.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000161
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pedimented pavilion,
    double doors flanked by overscale pointed-arch windows, three tall side windows and arched belfry
    openings fix the blank-tower stage-3 discrepancy with no regression; still held just below the bar
    because bounds are 18.0x11.5 m vs documented 34.5x46.5 ft (10.5x14.2 m) and the pyramidal tower cap/pavilion
    read small and plain.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.3475079
  lat: 43.650561800000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e12f1cbe3b5652c01f5db6e743d34540e12f1cbe3b5652c0c4a9205047d34540219d70653f5652c0c4a9205047d34540219d70653f5652c01f5db6e743d34540e12f1cbe3b5652c01f5db6e743d34540
  bbox:
  - -73.3476194
  - 43.6505098
  - -73.3473964
  - 43.6506138
publishable: false
---

# 07000161 — West Haven Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- One-story 3x3-bay clapboard church, slate gable roof, full entablature; two-stage clapboard bell tower over shallow pedimented entrance pavilion on east gable facade; overscale pointed-arch multi-light windows flanking double doors; 34.5x46.5 ft.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 274cd51c score 90.0, dist 0.0m, area 208m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: e68093fb (21, 19m), f7fbb972 (0, 182m). Anchor = footprint ring vertex-mean (-73.3475079, 43.650561800000006), never
the NRHP point ([-73.34752661399995, 43.65051056200008]). Identity: confident.
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 0°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.1, 3.9)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 4.6 m, roof ridge 8.2 m, overall 13.5 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.8/5**
(massing_roof 3, openings_bays 2.5,
features 2.5, materials_color 2.5,
footprint_fit 3.5). Identity: confident (score 90.0, 0.0m, area 207.8m2).
Footprint problem: none.
Largest discrepancy: Gable church and tower massing read, but tower is a blank solid with pyramidal cap, pedimented entrance pavilion and overscale pointed-arch windows flanking double doors are weak/absent, side fenestration sparse, beige instead of clapboard/slate contrast.

Stage-5 changes, addressing that discrepancy first: Pedimented entrance pavilion built on the east gable facade with double doors, overscale pointed-arch windows flanking the doors and three tall pointed-arch windows on each side elevation, tower given arched belfry openings on all faces with entablature bands and trim corner boards, so the clapboard/slate contrast and church identity read instead of a blank tower solid.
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
