---
nrhp_ref: 05001348
name: Wilmoth, Bernard E., House
state: west-virginia
county: barbour
city: Belington
address: 303 Dayton Blvd.
gers_id: a029325c-271e-4474-8eee-7c53ca0655c5
overture_version: 3
status: finished
held_reason: null
lon: -79.93842988333333
lat: 39.0292117
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001348
anchor:
  lon: -79.93842988333333
  lat: 39.0292117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fd38509610fc53c0edf4de73bb834340755b7dd00efc53c0e8c1dd59bb834340cf5ec7c90efc53c082f63471bc83434028efe3680efc53c070b9556bbc83434034f9c1540efc53c039526cbbbf83434098e60c7b10fc53c050c24cdbbf834340fd38509610fc53c0edf4de73bb834340
  bbox:
  - -79.9385124
  - 39.029155
  - -79.9383747
  - 39.0292925
publishable: true
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001348 — Wilmoth, Bernard E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Queen Anne/Craftsman house 1913, 2.5-story speckled tan brick, massed plan, corrugated steel cross-gable roof, dormers on all sides with patterned shingles and hipped roofs, dominant front Palladian dormer, circular ridge cresting, brick chimney, veranda on 1.5 sides with brick balustrade/supports and stone caps, protruding east/west bays, cut-stone steps. Photos: tan brick, steep cross gables, front dormer, full veranda with curved corner, bay windows.


## Match decision

Point-in-footprint score 90, 161.5 m2 incl. veranda trace; accepted.
Anchor = footprint ring vertex-mean (-79.93842988333333, 39.0292117),
never the NRHP point [-79.93841126799998, 39.02924127800003]. Footprint 161.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 11.0 m from nomination
description + photo proportion; Overture height 5.464415550231934 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: tangled hip base removed,
roof simplified to documented cross-gable planes; dominant front
Palladian dormer built out and glazed (arched centre + side lights)
with patterned-shingle banding and hipped cap; hipped patterned-shingle
dormers on remaining sides; veranda wrapped 1.5 sides (front + side
return) with curved corner deck/roof, brick balustrade with stone
coping, brick supports with stone caps; protruding side bays added;
circular ridge cresting along both ridges. `rounds/stage-5.gltf` ==
`candidate.gltf`; `render.png` regenerated. Held pending re-judge; not
re-judged by fixer.

## Stage 6 fix (held, pending re-judge)
Veranda roof rebuilt as two clean continuous roof planes plus a curved
corner disc at one height with trim fascia (fragmented shed shards
removed); front Palladian dormer rebuilt legible with trim-framed front
panel, separated arched centre and side lights with mullions, cornice
and hipped cap, patterned-shingle cheeks; side dormers explicitly
glazed (no blank banded triangles); side bays split into two sash
floors with a band instead of tall glazed doors. `rounds/stage-6.gltf`
== `candidate.gltf`; `render.png` regenerated. Held pending re-judge;
not re-judged by fixer.

## Judge reviews

# JUDGE — 05001348 Wilmoth, Bernard E., House

Independent judge (did not sculpt). Evidence: Section 7/photos (1913 Queen Anne/Craftsman 2.5-story speckled tan brick, massed plan, corrugated-steel cross-gable roof, dormers all sides with patterned shingles/hipped roofs, dominant front Palladian dormer, circular ridge cresting, brick chimney, veranda on 1.5 sides with brick balustrade/supports and stone caps, protruding east/west bays, cut-stone steps); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Cross-gable massing attempted but hip base plus two overlapping gables reads as a tangled roof; protruding east/west bays absent. |
| Openings/bays | 3.5 | Regular two-story sash and centre veranda door present; front Palladian dormer is a blank gable triangle without its window. |
| Features | 3.0 | Veranda supports/rail, side dormers and chimney present; veranda wraps only one side plus a deck strip, curved corner, patterned-shingle dormers, stone caps and ridge cresting missing. |
| Materials/color | 3.5 | Speckled tan brick and dark steel roof palette correct; dormer shingles not distinguished. |
| Footprint fit | 3.5 | Point-in-footprint score 90, 161.5 m2 including veranda trace; model volumes approximate massed plan. |

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Roof/dormer identity: overlapping hip+cross-gables and blank Palladian gable lose the dominant front dormer in the photos.

Specific fix instructions:
- Simplify to documented cross-gable roof planes, build front Palladian dormer with window and hipped patterned-shingle dormers all sides.
- Wrap veranda 1.5 sides with curved corner, brick balustrade/supports and stone caps; add protruding bays and ridge cresting.
- Regression/detail: sash rhythm regular; chimney present, silhouette defect is roof-plane overlap, not invented ornament.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Hip-base tangle is removed for cleaner cross-gables, ridge cresting, protruding bays and 1.5-side veranda with brick balustrade/supports are present, and sash rhythm shows no regression. But the veranda roof renders as fragmented dark shards, the Palladian dormer glazing is messy/illegible, the side dormer is a blank banded triangle and a side bay reads as tall glazed doors, so Features remains below pass level.
Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Fragmented veranda roof and illegible Palladian dormer lose the documented front identity.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)
The veranda roof is now two clean continuous planes with a curved corner at one height, the fragmented shards are gone, the front Palladian dormer reads with separated arched centre and side lights under a hipped cap, side dormers are glazed rather than blank banded triangles, and side bays read as two sash floors; cross-gable massing, ridge cresting, brick balustrade/supports and sash rhythm show no regression. Dormer glazing and patterned shingles remain coarse against the photos, so scores sit at pass level rather than above it.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Palladian dormer glazing and patterned-shingle cheeks remain coarse compared with the photographed dominant front dormer.
footprintProblem: none
