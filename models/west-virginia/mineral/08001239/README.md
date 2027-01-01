---
nrhp_ref: 08001239
name: Davis, Henry Glassaway, House
state: west-virginia
county: mineral
city: Piedmont
address: 15-17 Jones St.
gers_id: d7644e64-9707-4fe9-bd45-e5b4d70a3170
overture_version: 4
status: finished
held_reason: null
lon: -79.049321475
lat: 39.48215975
eave_height_m: 11.6
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001239
anchor:
  lon: -79.049321475
  lat: 39.48215975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000079b93e622ac353c0aa60f998b4bd43407a9400eb27c353c02dbb16e3b2bd43406aa510c825c353c0e8514c39babd4340332aba3f28c353c064f72eefbbbd434079b93e622ac353c0aa60f998b4bd4340
  bbox:
  - -79.0494619
  - 39.4820217
  - -79.049181
  - 39.4822978
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001239 — Davis, Henry Glassaway, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

TEXT-ONLY (nomination Photos PDF not digitized): Second Empire duplex 1871, three-bay four-story symmetrical painted brick, stone foundation, rectangular plan with rear wing, mansard dual-pitched hip roof, twelve gabled pedimented dormers, molded cornices, central cupola 16x8 ft with brackets/dentils, dual entry porches with pilasters, projecting side bays with paired 2/2 sash each story, central recessed bay, second-story bay windows over porches, six third-story windows front, four front dormers, side/rear 4/4 sash, interior chimneys, three-story rear wing with porches.
Text-only: NPS Photos PDF is a not-digitized placeholder; model from Section 7 text only.

## Match decision

Point-in-footprint score 90, 384.8 m2 rectangle incl. rear wing zone; accepted, text-only labelled, no photo review claimed.
Anchor = footprint ring vertex-mean (-79.049321475, 39.48215975),
never the NRHP point [-79.04937890499997, 39.482096273000025]. Footprint 384.8 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.6 m, total 15.8 m from nomination
description + photo proportion; Overture height 5.661504745483398 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge; text-only, no photo review)
Implemented JUDGE.md fixes, largest first: projecting side bays built
out with paired 2/2 sash each story and recessed centre bay with dual
doors/porches; second-story bay windows added over both porches;
third-story front now reads six windows; dormers completed to twelve
(4 front, 3+3 sides, 2 rear); cupola raised/detailed to documented
16x8 ft with windows, bracket/dentil cornice and pyramid cap; dual
interior chimneys each side between dormers (one with rounded hood);
rear-wing full-width porches on three elevations; molded cornices at
both mansard breaks, removed brackets not modelled. Painted-brick
colour cannot be verified (Photos PDF not digitized) and is labelled
ASSUMED in sculpt.py; palette desaturated accordingly.
`rounds/stage-5.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Stage 6 fix (held, pending re-judge; text-only, no photo review)
Cupola raised clear of the mansard on a plinth with corner pilasters,
arched windows, bracket/dentil cornice on all four sides and finial,
so the documented 16x8 ft feature reads; bracketed molded cornice
added under the mansard, story belt courses, window lintel strips and
stone-foundation band strengthen the features/materials read from text
only. Painted-brick colour remains ASSUMED (Photos PDF not digitized),
palette paler/desaturated; no colour evidence invented.
`rounds/stage-6.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 08001239 Davis, Henry Glassaway, House

Independent judge (did not sculpt). Evidence: Section 7 text only, Photos PDF not digitized (1871 Second Empire duplex, three-bay four-story symmetrical painted brick, stone foundation, rectangular plan with rear wing, mansard dual-pitched hip, twelve gabled pedimented dormers, molded cornices, central 16x8 ft cupola with brackets/dentils, dual entry porches, projecting side bays with paired 2/2 sash, central recessed bay, second-story bay windows over porches, six third-story front windows, four front dormers, interior chimneys, rear wing with porches); render and sculpt.py inspected, no photo review claimed (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Four-story mansard block, rear wing and cupola present, but cupola is a low flat box/pyramid and projecting side bays/central recess are flattened into one slab front. |
| Openings/bays | 3.0 | Dual doors and four front dormers present; only 10 of 12 dormers, side paired bays and second-story bay windows over porches missing, third-story front six not read. |
| Features | 3.0 | Dual porches, brackets and chimneys present; cupola brackets/dentils, porch bay windows and rear-wing porches absent, two chimneys vs dual chimneys each side in text. |
| Materials/color | 3.0 | Red brick asserted where text says painted brick with no photo to verify colour; trim contrast invented. |
| Footprint fit | 3.5 | Point-in-footprint score 90, 384.8 m2 rectangle including rear-wing zone; text-only identity, outline does not separate wing/bays. |

Final scores: 3.5/3.0/3.0/3.0/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Side bays/cupola: projecting paired-sash bays and the bracketed central cupola, the duplex identity features, are flattened/token.

Specific fix instructions:
- Project side bays with paired sash each story, recess centre bay, add bay windows over porches and remaining dormers to twelve.
- Raise/detail cupola to 16x8 ft with brackets/dentils; add rear-wing porches and verify painted-brick colour or label it assumed.
- Regression/detail: dormer rhythm regular where present; no photo evidence, so all colour/ornament beyond text is unevidenced complexity.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Text-only re-judge, no photo review claimed. Projecting side bays, recessed centre, bay windows over porches, six third-story front windows, twelve dormers, rear-wing porches and dual chimneys each side now match the text; cupola is raised but still low/hidden in render. Painted-brick colour is labelled ASSUMED in sculpt.py and desaturated, which is honest, but it remains unverified, so Materials stays at 3.0.
Final scores: 3.5/3.5/3.5/3.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Brick colour is assumed with no digitized photo to verify the painted finish.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)
Text-only re-judge, no photo review claimed. The documented central cupola now rises clear of the mansard on a plinth with pilasters, arched windows, bracket/dentil cornice and finial, and the bracketed cornice under the mansard, story belt courses, lintel strips and stone-foundation band are legible in the render; projecting side bays, recessed centre, twelve dormers, bay windows over porches, rear-wing porches and dual chimneys from stage 5 show no regression. Painted-brick colour remains labelled ASSUMED and paler/desaturated with no colour evidence invented, so Materials stays at 3.0, but the completed text-documented features now carry the mean to pass level.
Final scores: 3.5/3.5/4.0/3.0/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Brick colour is assumed with no digitized photo to verify the painted finish.
footprintProblem: none
