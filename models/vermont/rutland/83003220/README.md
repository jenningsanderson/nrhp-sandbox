---
nrhp_ref: '83003220'
name: Smith, Simeon, House
state: vermont
county: Rutland
city: West Haven
address: W. Haven Rd.
gers_id: 585c5d32-1e6d-472c-aeff-8cc44fea0b5e
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Invented porch removal
  and the Federal entrance surround fix stage 3, and fenestration is confined to the main block with regular
  sash; still held because the 42x22 ft I-house, 18x26 ft wing and rear lean-to fill one full-height 22.7x10.4
  m rectangle, wing/lean-to shown only by overlay roofs/partition strips.
lon: -73.2995114
lat: 43.6364183
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003220
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Invented porch
    removal and the Federal entrance surround fix stage 3, and fenestration is confined to the main block
    with regular sash; still held because the 42x22 ft I-house, 18x26 ft wing and rear lean-to fill one
    full-height 22.7x10.4 m rectangle, wing/lean-to shown only by overlay roofs/partition strips.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: wing/lean-to merged in footprint outline
sculpt: sculpt.py
anchor:
  lon: -73.2995114
  lat: 43.6364183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000159b45de285352c09bbee83c74d14540d982948e285352c07c3da94077d14540fbbc981c2d5352c0b73bb54478d14540dda3ed4e2d5352c0b2b2c75576d145408a7db89a2b5352c0be6081f975d14540e4ae14b82b5352c012ef4adc74d14540159b45de285352c09bbee83c74d14540
  bbox:
  - -73.2996404
  - 43.6363598
  - -73.2993504
  - 43.6364828
publishable: false
---

# 83003220 — Smith, Simeon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Simeon Smith House: Federal clapboard I-house 2.5 stories, 42x22 ft, 5-bay south front, slate shallow gable roof, elaborate entrance surround, 2/2 sash louvered shutters, 18x26 ft 1.5-story wing at NW, shed lean-to across north rear.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 585c5d32 score 38.0, dist 2.0m, area 203m2; evidence ['dist 2.0m']. Rejected neighbours: 05e73784 (0, 150m), 0f5b002b (0, 135m). Anchor = footprint ring vertex-mean (-73.2995114, 43.6364183), never
the NRHP point ([-73.29943849199998, 43.636479965000035]). Identity: matched (score>=34).
Footprint problem: wing/lean-to merged in footprint outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 171°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 2 side bays, window bands [(1.0, 2.8), (3.9, 5.7)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.2 m, roof ridge 9.4 m, overall 9.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.9/5**
(massing_roof 3.0, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: matched (score 38.0, 2.0m).
Footprint problem: wing/lean-to merged in footprint outline.
Largest discrepancy: 42x22 ft I-house plus 18x26 ft wing and rear lean-to filled as one 22.7x10.4 m gable rectangle with no wing/lean-to partition; a front porch is modelled where the photo shows an elaborate entrance surround only, and side elevations carry two oversize window slabs instead of the documented 2/2 sash rhythm.

Stage-5 changes, addressing that discrepancy first: Invented front porch removed; elaborate Federal entrance surround built at the centre of the five-bay south front (pilasters, entablature, fanlight arch over the door); main I-house fenestration confined to the central documented block with partition strips, a lower 1.5-story wing roof at one end and a shed lean-to roof strip across the rear, so wing/lean-to read separately from the 42x22 ft main house; regular narrower 2/2 sash.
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
