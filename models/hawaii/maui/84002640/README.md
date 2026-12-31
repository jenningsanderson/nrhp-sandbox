---
nrhp_ref: 84002640
name: Hardy House
state: hawaii
county: Maui
city: Makawao
address: 808 Makawao Ave.
gers_id: d094e916-b818-4c9a-a503-e4fdce3c1a03
status: finished
held_reason: null
lon: -156.320786
lat: 20.848885
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002640
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 4d5cc557-f12c-45ad-8e8c-c605b456397b
  judge_agent: 299ffd6b-792f-4772-b83b-1e747b93c15e
  fix_agent: 5ab634d2-e8c3-4ab4-9570-4a9b7abbecad
  rejudge_agent: 26c99013-fc25-406e-92f9-0e94482901b2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.320786
  lat: 20.848885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000000d1d3ba8448a63c072c0ae264fd934405ad427b9438a63c0c2f9d4b14ad93440e4a3c519438a63c0d06053e751d9344096ecd808448a63c080272d5c56d934400d1d3ba8448a63c072c0ae264fd93440
  bbox:
  - -156.320881
  - 20.848796
  - -156.320691
  - 20.848974
publishable: true
---

# 84002640 - Hardy House

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final = stage 3,
judge later by separate agent). Rounds `rounds/stage-1.gltf`,
`stage-2.gltf`, `stage-3.gltf` (= candidate). Rendered `render.png` via
`pipeline/render_gltf_png.py`, compared with nomination photo. No generator,
no photo textures. Index/county README are coordinator's; not touched.

## Evidence
Section 7 read; Photo p.1 front from west viewed. Details in sculpt.py docstring.

## Match decision
Nearest d094e916 accepted, 19.6m, 14.7x14.0m vs 50ft (15.2m) facade, Overture height 5.04m.

## Stages
1 T-plan head/wing/pent/veranda; 2 columns/rails/openings/bay; 3 shutters/vent/chimney/brackets.

## Gaps / held flags
T-plan approximated in rectangle envelope. Eave 6.2 m, total 8.8 m.

## Stage 5 fix round (judge HELD 3.20)
Chimney now red brick (accent reassigned to brick [0.55,0.26,0.18];
only four materials exist, so shutters use the muted grey-green roof
tone and windows/vent are pale); shutters narrowed (0.34 m) and inset
clear of glazing with pediment caps added, restoring window/shutter
rhythm. `rounds/stage-5.gltf` saved, render re-checked. FOOTPRINTS
unchanged.

## Judge reviews

# JUDGE — 84002640 Hardy House

Independent judge (did not sculpt these models). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3 (SKILL.md judge loop). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.0/3.0/3.0/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Chimney renders dark green (accent material reused) instead of red brick, and oversized green shutter slabs merge with windows into solid green blocks, losing the pedimented window/dark-green louvered shutter rhythm in Section 7/Photo p.1.

Independent judge (did not sculpt). Evidence: Section 7 (1897 T-shaped house, 2-story head + single-story wing, gable over bedrooms, double-pitched living-room roof, pent rear roof, side bay with shingle roof, louvered gable vent, 50x~7 ft veranda with 7 chamfered columns/gingerbread brackets continuing 15 ft around corner, 24 ft upper veranda with 4 columns, pedimented windows/doors with dark-green louvered shutters) and Photo p.1 front from west (white house, 2-story gable left with upper veranda, 1-story corrugated wing right, lower veranda full width). Render compared.
- Massing/roof 3.5: closest of this batch — 2-story head, 1-story wing, both verandas and roof variety recognisable; T-plan approximated inside rectangle, corner veranda returns and pent roof barely legible, bay protrudes beyond envelope.
- Openings/bays 3.0: regular front bays, central doors and upper openings present; four veranda doors from text not distinct, pediments absent.
- Features 3.0: columns, rails, brackets, vent, bay and chimney attempted; upper rail is plain not X-pattern in photo, brackets generic blocks.
- Materials/color 3.0: white/pale walls and grey corrugated roofs plausible, green shutters correct hue but overscaled; green chimney contradicts red brick (detail-pass failure).
- Footprint fit 3.5: nearest d094e916, 19.6 m, 14.7x14.0 m vs 50 ft (15.2 m) facade is size-convergent; rectangle vs T-plan and unverified anchor cap the score.
Regression/detail: stage-3 shutters/chimney add named features but with wrong scale/colour; bay rhythm itself remains regular.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Chimney now red brick and shutters narrowed/inset clear of glazing with pediment caps, restoring pedimented window/shutter rhythm vs Section 7/Photo p.1; remaining gaps are muted grey-green (not dark-green louvered) shutters, greenish roof tone, plain upper rail vs X-pattern, T-plan approximated in rectangle, corner veranda return/pent roof barely legible, and a reddish upper door from accent reuse.
Regression check: No regression — oversized green shutter slabs and green chimney fixed, regular bays/columns/brackets/vent/bay retained, no over-complication. Footprint unchanged 3.5 (19.6 m, 14.7x14.0 m vs 50 ft facade, anchor unverified). Mean >=3.5, none <3, footprint >=3, hence PASS.
