---
nrhp_ref: '91000986'
name: Cedar Draw School
state: idaho
county: twin-falls
city: Buhl
address: 4300 N. Rd. between 1900 and 2000 E.
gers_id: 9709e10b-183d-4551-8da2-a5f2b3506f52
overture_version: 4
status: finished
held_reason: null
lon: -114.6686725
lat: 42.622185
eave_height_m: 5.4
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000986.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000986.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000986
sculpt: sculpt.py
anchor:
  lon: -114.6686725
  lat: 42.622185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000020ea14acdaa5cc052d66f26a64f4540020ea14acdaa5cc07e39b35da14f45400490dac4c9aa5cc07e39b35da14f45400490dac4c9aa5cc052d66f26a64f4540020ea14acdaa5cc052d66f26a64f4540
  bbox:
  - -114.66878
  - 42.622112
  - -114.668565
  - 42.622258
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

# 91000986 — Cedar Draw School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangle school on raised basement, hipped asphalt roof appearing as two front-facing gables from north with belfry between them, centred south roof gable, interior brick chimney at NE ridge, 1/1 sash (one 6/1 west), boarded basement windows, west below-grade storage shed roof, south basement entry shed roof with parapet, steel siding matching clapboard width, east garage/deck addition demoted. Photos SW/NE show banked classroom windows, open belfry, tall chimney.

## Match decision

nearest 6.6m <=25m assumptive flagged (score 33.4); 17.6x16.1m outline matches school incl. raised basement.
Candidate 9709e10b-183d-4551-8da2-a5f2b3506f52 v4 score 33.4, dist 6.6m, area 284.2m2, height 6.072803974151611, evidence ['dist 6.6m']; assumptive flagged (score<34, nearest<=25m).
Anchor = footprint ring vertex-mean (-114.6686725, 42.622185), never the NRHP point [-114.66848445899996, 42.62215252100003].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 5.4 m / total 9.4 m from nomination stories/dimensions and photo proportion.
Wall [0.78, 0.72, 0.62, 1], roof [0.34, 0.3, 0.27, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Belfry bell not documented; garage addition not modelled as historic. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Belfry rebuilt open with corner posts, visible bell and pyramidal cap, centred between the two north gables and seated on the roof; brick chimney at NE ridge; plain 1/1 sash split (6/1 west); south basement-entry and west storage shed roofs carried on full walls with parapet, no floating slabs; boarded basement windows as boards.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: open belfry enlarged (posts at 2.5m square, bell r0.55, cap to 9.9m) between north gables; walls light siding [0.88,0.86,0.80] and light raised basement, white baseColorFactor over texture (no double-darkening), plain sash accent.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 91000986 — Cedar Draw School — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.5/2.5/3.0/3.5 = 3.2
Verdict: HELD
Largest discrepancy: The belfry is a solid cream box/dormer instead of the open belfry between the two north gables.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Raised-basement rectangle, two front-facing north gables, banked classroom windows, centred south gable, boarded basement windows and shed-roofed basement/storage projections are recognisable. The signature belfry is solid and misplaced on the slope, chimney is cream rather than brick, sash have no 1/1 division, and the west/south shed roofs float as unsupported slabs. Steel siding colour is plausible; east garage/deck demotion is acceptable but should not read as extra canopies.

## Fix instructions (next round)

- Rebuild belfry open with posts, bell opening and cap, centred between north gables.
- Brick chimney at NE ridge; add plain 1/1 sash split (6/1 west).
- Support shed roofs with walls/parapet as documented; remove floating slab look.

Final scores: 3.5/3.5/3.5/3/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Open belfry is present but undersized, and grey walls/dark basement are far darker than the light siding in photos.
footprintProblem: none
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Belfry cap is broad and flat with thin posts, and boarded basement windows read as small dark squares rather than boards.
footprintProblem: none
