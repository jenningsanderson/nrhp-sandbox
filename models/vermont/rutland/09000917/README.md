---
nrhp_ref: 09000917
name: Braintree School
state: vermont
county: Rutland
city: Pawlet
address: 9 Warren Switch Rd.
gers_id: aecd0089-0b7d-492d-8086-65c2adfcb95e
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Centred gable-front
  door with oval date plate, splayed lintels, restored four-window side bank and brick/slate/stone colours
  fix stage 3 with no regression; held just below the bar only on footprint/identity: assumptive-nearest
  footprint 15.7 m from the NRHP point, woodshed/outhouse not modelled.'
lon: -73.2350254
lat: 43.3690983
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000917
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Centred gable-front
    door with oval date plate, splayed lintels, restored four-window side bank and brick/slate/stone colours
    fix stage 3 with no regression; held just below the bar only on footprint/identity: assumptive-nearest
    footprint 15.7 m from the NRHP point, woodshed/outhouse not modelled.'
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
footprint_problem: assumptive nearest footprint; woodshed/outhouse not in footprint
sculpt: sculpt.py
anchor:
  lon: -73.2350254
  lat: 43.3690983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a7bd778a0b4f52c0f899c46a3daf454013a8b4b4094f52c0690def833daf4540b49f7bc5094f52c062e822cf3faf454047b53e9b0b4f52c0f174f8b53faf4540a7bd778a0b4f52c0f899c46a3daf4540
  bbox:
  - -73.2350834
  - 43.3690618
  - -73.2349674
  - 43.3691348
publishable: false
---

# 09000917 — Braintree School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1852 one-story gable-front Federal brick school, slate roof, stone foundation, splayed wood lintels, oval date plate over front door, later bank of four side windows; associated woodshed/outhouse separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen aecd0089 score 24.3, dist 15.7m, area 71m2; evidence ['dist 15.7m']. Rejected neighbours: a64094db (0, 185m), c3e41df6 (0, 136m). Anchor = footprint ring vertex-mean (-73.2350254, 43.3690983), never
the NRHP point ([-73.23513387399998, 43.36892628900006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest footprint; woodshed/outhouse not in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 2°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.0, 2.8)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 3.6 m, roof ridge 6.2 m, overall 6.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.6/5**
(massing_roof 3, openings_bays 2.5,
features 2.5, materials_color 2,
footprint_fit 3). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged) (score 24.3, 15.7m, area 70.7m2).
Footprint problem: assumptive nearest footprint; woodshed/outhouse not in footprint.
Largest discrepancy: Small gable-front school reads, but front door/oval date plate and splayed lintels are distorted/absent, later four-window side bank reduced to two windows, beige instead of Federal brick with slate roof/stone foundation.

Stage-5 changes, addressing that discrepancy first: Front (east gable) door centred with an oval date plate above it, splayed-lintel trim strips over the front and side windows, the later bank of four tall side windows restored on both side elevations (front/side bay counts un-swapped), taller stone-foundation band, and brick/slate colours darkened so the Federal brick school reads.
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
