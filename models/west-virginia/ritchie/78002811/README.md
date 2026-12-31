---
nrhp_ref: '78002811'
name: Old Stone House
state: west-virginia
county: ritchie
city: Pennsburo
address: 310 W. Myles Ave.
gers_id: 06529ef2-0fb4-45b6-870e-a2117f4f678b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.9720187125
lat: 39.2847454375
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002811
anchor:
  lon: -80.9720187125
  lat: 39.2847454375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000037120df7363e54c0a4e430f378a44340d15d6d20383e54c0a3d57f8c6fa44340dfe6e84c353e54c0620097b66ea44340bb55212f353e54c0a90881a66fa443402c280cca343e54c0bb174e886fa44340685a6265343e54c02b7f08bb72a443407478ad29353e54c04822eaf472a443408ceb2983343e54c02881cd3978a4434037120df7363e54c0a4e430f378a44340
  bbox:
  - -80.9721757
  - 39.2846287
  - -80.971948
  - 39.2849411
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002811 — Old Stone House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, pending re-judge; stage 4 was the judge gate).

## Evidence

2.5-story uncoursed field-stone house, gable roof, 5-bay front x 2-bay depth, 5 openings each front level, 2 front dormers, 1-story porch across stone front, interior end chimneys; long 2-story frame rear addition, hip roof, ~6x2 bays, random fenestration, side porches, 2 corbelled chimneys. Photo: stone gable end to street, long front with porch, dormers, frame ell behind.

## Match decision

Point-in-footprint + name-sim 0.81 score 110.3, 476 m2 merged stone+frame trace (flagged merged); both sections modelled distinctly.
Anchor = footprint ring vertex-mean (-80.9720187125, 39.2847454375),
never the NRHP point [-80.97211973299994, 39.28484638300006]. Footprint 475.6 m2,
dist 0.0 m, score 110.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Old Stone House Museum. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.8 m from nomination
description + photo proportion; Overture height 5.548062801361084 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix

Stage 5 (judge fix, HELD 3.00): frame ell given light clapboard (trim) material with horizontal shadow lines, stone texture retained only on the stone section, foundations distinguished; frame side porches both sides, rear dormer, gable-end ground/attic openings, random/adjoining frame fenestration, stepped corbelled chimney caps, chamfered frame corner and well lattice. `rounds/stage-5.gltf` = `candidate.gltf`, render `rounds/stage-5.png`; pending independent re-judge, status remains held.

## Judge reviews

# JUDGE — 78002811 Old Stone House

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (2.5-story uncoursed field-stone, gable roof, 5-bay front x 2-bay depth, 5 openings each front level, 2 front dormers + 1 rear, 1-story porch across stone front, interior end chimneys; long 2-story frame rear addition, hip roof, c.6x2 bays, random fenestration, side porches, 2 corbelled chimneys) and Photo (stone gable end, long front with porch/dormers, frame ell behind); candidate render and sculpt.py inspected, geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Stone gable block + long lower hip-roof frame ell + front porch read correctly; ell is very long (29 m) and dominates, stone block proportions stretched vs photo. |
| Openings/bays | 3.0 | Stone front 4 windows + centre door / 5 upper, 2 front dormers correct; gable-end ground openings and rear dormer missing, frame fenestration regularised to even bays vs documented random/adjoining windows. |
| Features | 3.0 | Front porch columns, dormers, 4 chimneys present; frame side porches, chamfered frame corner, corbelled chimney caps and well lattice absent. |
| Materials/color | 2.5 | Stone-grey palette plausible for stone section, but frame addition is modelled in the same stone texture/colour — photo/text require distinct light frame/clapboard ell, so the two-section identity is lost. Roof uniformly dark. |
| Footprint fit | 3.0 | Point-in-footprint, name-sim 0.81, 475.6 m2 merged stone+frame trace (flagged); both sections modelled distinctly in plan, rectangular volumes approximate merged outline. |

Final scores: 3.5/3.0/3.0/2.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: Frame rear addition rendered as stone — same grey stone texture as the field-stone house — erasing the documented stone-vs-frame contrast that defines the building.

Specific fix instructions:
- Give frame ell light clapboard siding texture/colour distinct from uncoursed stone; keep stone texture only on stone section, add stone foundation/porch distinction.
- Add frame side porches, rear dormer, gable-end ground openings; break frame fenestration into documented random/adjoining groups, corbel chimney caps.
- Regression/detail pass: stone front rhythm regular and correct; do not regularise frame windows further. No prior judged round.

footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (stone gable + long hip ell + porch, proportions stretched); Openings/bays 3.5 (rear dormer, gable-end ground/attic, random/adjoining frame fenestration); Features 3.5 (frame side porches, corbelled caps, chamfered corner, well lattice); Materials/color 3.5 (light clapboard ell vs stone section now distinct, foundations distinguished, grid overdone, roof uniformly dark); Footprint fit 3.0 (point-in-footprint merged stone+frame trace, sections distinct in plan). Regression: stone/frame contrast restored, no regularised-bay error.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: 29 m frame ell still dominates the stone block and its shadow-line grid reads as scaffolding; merged footprint is approximated by rectangular volumes.
footprintProblem: merged
