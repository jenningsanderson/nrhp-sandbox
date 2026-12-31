---
nrhp_ref: '77000101'
name: Sudbury Congregational Church
state: vermont
county: Rutland
city: Sudbury
address: VT 30
gers_id: 228e18f1-fca1-4647-8cb8-6e47e9e9b44a
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Pedimented vestibule
  with two round-headed doors/Palladian window, semicircular-louver tower openings, Gothic pinnacles,
  modillion band and regular tall side sash fix stage 3 with white clapboard contrast; still held because
  vestibule/tower read small at the far gable end, pinnacles are tiny, and the long meetinghouse block
  remains plain within 18.1x13.8 m bounds.
lon: -73.203986
lat: 43.7995641
eave_height_m: 7.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000101
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Pedimented vestibule
    with two round-headed doors/Palladian window, semicircular-louver tower openings, Gothic pinnacles,
    modillion band and regular tall side sash fix stage 3 with white clapboard contrast; still held because
    vestibule/tower read small at the far gable end, pinnacles are tiny, and the long meetinghouse block
    remains plain within 18.1x13.8 m bounds.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: named candidate is town hall use; footprint is meetinghouse block + vestibule
sculpt: sculpt.py
anchor:
  lon: -73.203986
  lat: 43.7995641
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065b4441d0c4d52c0736d03d259e64540bd0adfb10e4d52c0f5e9c2595be645405db75219104d52c0ce20996956e645400561b8840d4d52c04ca4d9e154e6454065b4441d0c4d52c0736d03d259e64540
  bbox:
  - -73.2041076
  - 43.7994654
  - -73.2038644
  - 43.7996628
publishable: false
---

# 77000101 — Sudbury Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1807 Sudbury Meetinghouse: large 2-story frame, white clapboard, gable roof, projecting pedimented vestibule with two round-headed doors + Palladian window above, square tower with semicircular louver and Gothic embellishments (steeple removed), modillion cornice, 20/20 and 6/6 sash.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 228e18f1 score 46.3, dist 6.7m, area 248m2, named 'Sudbury Town Hall'; evidence ['dist 6.7m', "name-sim 0.52 'Sudbury Town Hall'"]. Rejected neighbours: 522d524b (12, 28m), 9be355ae (8, 32m). Anchor = footprint ring vertex-mean (-73.203986, 43.7995641), never
the NRHP point ([-73.20383199599996, 43.799514858000066]). Identity: confident.
Footprint problem: named candidate is town hall use; footprint is meetinghouse block + vestibule.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 68°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.1, 3.4), (4.6, 6.6)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 7.0 m, roof ridge 10.5 m, overall 15.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.3/5**
(massing_roof 2.5, openings_bays 2,
features 2, materials_color 2,
footprint_fit 3). Identity: confident (score 46.3, 6.7m, area 247.9m2, chosen 'Sudbury Town Hall').
Footprint problem: named candidate is town hall use; footprint is meetinghouse block + vestibule.
Largest discrepancy: Gable meetinghouse mass only: square Gothic-embellished tower with pinnacles/semicircular louver replaced by pyramidal cap, pedimented vestibule with two round-headed doors and Palladian window absent, side sash sparse, beige instead of white clapboard.

Stage-5 changes, addressing that discrepancy first: Pedimented vestibule built on the east front with two round-headed doors and a Palladian window above, square tower given semicircular-louver arch openings, Gothic corner pinnacles and trim corner boards (replacing the plain pyramidal-cap reading), modillion cornice band with brackets, and regular tall side sash on both elevations; white clapboard against the dark roof.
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
