---
nrhp_ref: '88000654'
name: Damon Hall
state: vermont
county: Windsor
city: Hartland
address: US 5 and VT 12
gers_id: 92f5154b-0bca-45a0-8eec-e577e208f0d1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Bays un-swapped:
  gabled portico and triptych wall dormer on the 3-bay front, 7-bay facade with oculus gable/dormer/brick
  piers and modillion cornice now read, no regression; still held: brick is saturated flat red, chimney
  caps are odd notched blocks, portico columns thin.'
lon: -72.399636625
lat: 43.5414546
eave_height_m: 8.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000654
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Bays un-swapped:
    gabled portico and triptych wall dormer on the 3-bay front, 7-bay facade with oculus gable/dormer/brick
    piers and modillion cornice now read, no regression; still held: brick is saturated flat red, chimney
    caps are odd notched blocks, portico columns thin.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none major
sculpt: sculpt.py
anchor:
  lon: -72.399636625
  lat: 43.5414546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3b6c71c951952c05972704452c54540602e98ae961952c0072461df4ec545408cedff2d921952c075d256804ac54540dad59a9c901952c0c62066e54dc54540e3b6c71c951952c05972704452c54540
  bbox:
  - -72.3998219
  - 43.5413361
  - -72.3994514
  - 43.5415731
publishable: false
---

# 88000654 — Damon Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 3.0/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Damon Hall town hall, rectangular c.40x90ft, longer dimension parallel Route 12, slate hip roof deeply projecting eaves modillion cornice (Section 7).
- Three-bay main southeast facade central gabled entrance portico stuccoed columns, pedimented wall dormer triptych window above.
- Seven-bay southwest facade brick piers, pedimented gable oculus, central slate gabled dormer paired sash. Photos viewed.

## Match decision

confident (named Hartland Town Hall, point-in-footprint, score 102.8); footprint 26.8x13.8m matches 90x40ft. Chosen 92f5154b-0bca-45a0-8eec-e577e208f0d1 score 102.8, dist 0.0m,
area 370.4m2, Overture height 14.2, name 'Hartland Town Hall (Damon Hall)',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.51 'Hartland Town Hall (Damon Hall)'"]. Anchor = footprint ring vertex-mean
(-72.399636625, 43.5414546), never the NRHP point [-72.39967952199999, 43.54140222500007].
Footprint problem: none major.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.4m/hip 12.2m; Overture height 14.2m.
4. Judge gate (stage 3, HELD mean 3.0/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Bays un-swapped: gabled entrance portico with stuccoed columns moved to the three-bay southeast (short) front with triptych pedimented wall dormer above it, seven-bay southwest facade given its pedimented centre gable with oculus, paired-sash dormer and brick piers, modillion cornice (brackets + double band) on all elevations; misplaced roof dormers removed.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
