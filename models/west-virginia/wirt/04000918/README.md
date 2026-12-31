---
nrhp_ref: 04000918
name: Wirt County Courthouse
state: west-virginia
county: wirt
city: Elizabeth
address: Washington St.
gers_id: 79e0327a-17b7-4c16-a627-16f7762ff19c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.39414825
lat: 39.0635364625
eave_height_m: 8.2
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000918
anchor:
  lon: -81.39414825
  lat: 39.0635364625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000018601f9d3a5954c0857588241f8843400c59ddea395954c0f74a0ff91d884340b32a1d07395954c02068603f1f884340bfa7284d395954c019eda7b51f8843407ed5dbb0375954c0fb850d05228843402ba96e89375954c00c67c8c2218843408bb443b2365954c000cd7bf722884340a86b92c4375954c0c466dbc424884340d188e30a395954c0fed478e926884340f4160fef395954c0d5b727a3258843400c2bcbc6395954c0bd19355f25884340b80f2f3e3b5954c07da6a844238843407679292b3c5954c00690ebf0218843407c0bebc63b5954c02b244f4821884340175ae7293c5954c0e9aa8aba208843403b3602f13a5954c0617193ac1e88434018601f9d3a5954c0857588241f884340
  bbox:
  - -81.3942974
  - 39.0634147
  - -81.3939634
  - 39.0636875
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000918 — Wirt County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, pending re-judge; stage 4 was the judge gate).

## Evidence

2.5-story Neo-Classical brick courthouse, stone foundation, rectangular with flat-roof 2-story side wings and rear wing, full-height centred portico 4 Ionic columns + pilasters, dentiled pediment with star circle, balcony above entrance, 4/4 sash with stone water table, quoins, hip roof, shed dormers 5 windows each side, rear pediment fanlight, centred cupola with clock each face, balustrade/finials. Photo: portico front, clock cupola.

## Match decision

Point-in-footprint + name-sim 1.00 score 115, 427 m2 incl. wings; accepted.
Anchor = footprint ring vertex-mean (-81.39414825, 39.0635364625),
never the NRHP point [-81.39415857699998, 39.06349703700005]. Footprint 426.6 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Wirt County Courthouse. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 15.5 m from nomination
description + photo proportion; Overture height 8.79513931274414 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix

Stage 5 (judge fix, HELD 3.30): wide shed dormers with 5 windows each side; wing front/side windows, rear paired sets and rear pediment fanlight; quoins, Ionic pilasters/capitals, dentil bands, balcony slab+brackets; cupola clock stage raised/narrowed with clock+vent on each elevation, balustrade and corner finials; pediment gable stone-pale. `rounds/stage-5.gltf` = `candidate.gltf`, render `rounds/stage-5.png`; pending independent re-judge, status remains held.

## Judge reviews

# JUDGE — 04000918 Wirt County Courthouse

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (2.5-story Neo-Classical brick, flat-roof 2-story side wings + rear wing, full-height portico 4 Ionic columns + pilasters, dentiled pediment with star circle, balcony, 4/4 sash, stone water table, quoins, hip roof, shed dormers 5 windows each side, rear pediment fanlight, centred clock cupola, balustrade/finials) and Photo (portico front, clock cupola); candidate render and sculpt.py inspected, geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Rectangular main block, hip roof, lower flat-roof side/rear wings, portico and centred cupola all present; cupola is a squat square block + pyramid vs taller clock stage in photo, wing heights nearly main eave. |
| Openings/bays | 3.0 | Front 2 windows each side of entrance both floors and balcony door correct; wing front windows missing, shed dormers modelled as single-window dormers not 5-window shed dormers, rear elevation sparse (no rear pediment fanlight, paired-window sets simplified). |
| Features | 3.0 | 4 portico columns, pediment disc (star token), balcony rail, clock disc, cornice/water-table bands present; Ionic pilasters/capitals, quoins, dentils, balcony brackets, cupola balustrade/finials and vents absent. |
| Materials/color | 3.5 | Red brick, pale stone trim/foundation, dark hip roof match photo/text; trim bands thin, portico columns/pediment not stone-pale in render. |
| Footprint fit | 3.5 | Point-in-footprint, name-sim 1.00, 426.6 m2 incl. wings; rectangular volumes + base slab approximate outline, portico projects beyond trace. |

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Documented identity details are tokenised — 5-window shed dormers, wing windows, quoins/pilasters and cupola balustrade/finials missing, leaving a generic brick block behind a correct portico.

Specific fix instructions:
- Rebuild side dormers as wide shed dormers with 5 windows each; add wing front/side windows, rear paired windows and rear pediment fanlight.
- Add quoins, portico pilasters, dentil band, balcony brackets; raise cupola clock stage, add balustrade/finials and clock faces on each elevation.
- Regression/detail pass: bay rhythm regular, no regression; silhouette portico/cupola correct. No prior judged round.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (hip block, wings, portico, raised/narrowed cupola; cupola still squat behind hip in render); Openings/bays 3.5 (5-window shed dormers, wing/rear paired windows, rear fanlight); Features 3.5 (quoins, Ionic pilasters/capitals, dentils, balcony brackets, balustrade/finials, clocks/vents all faces); Materials/color 3.0 (red brick/dark roof correct, pale accent windows/clock over-bright); Footprint fit 3.5 (point-in-footprint name-sim 1.00, portico projects beyond trace). Regression: dormer/window regularity correct, clock disc is the detail error.

Final scores: 3.5/3.5/3.5/3.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Cupola clock reads as an oversized white spoked wheel and windows as white X panels, undermining the otherwise corrected dormers/quoins/pilasters.
footprintProblem: none
