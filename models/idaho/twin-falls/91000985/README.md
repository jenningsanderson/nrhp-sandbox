---
nrhp_ref: '91000985'
name: Pleasant Valley School
state: idaho
county: twin-falls
city: Kimberly
address: 3501 E. 3100 N.
gers_id: dd5e5659-8758-4ab5-bda5-fc4fcd6bd8a6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3634915
lat: 42.446564499999994
eave_height_m: 3.6
total_height_m: 7.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000985
sculpt: sculpt.py
anchor:
  lon: -114.3634915
  lat: 42.446564499999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b7efca545975cc049d6e1e82a3945406b7efca545975cc0b03731242739454073f1b73d41975cc0b03731242739454073f1b73d41975cc049d6e1e82a3945406b7efca545975cc049d6e1e82a394540
  bbox:
  - -114.363626
  - 42.446507
  - -114.363357
  - 42.446622
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 91000985 — Pleasant Valley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story clapboard school, hipped wood-shingle roof, rock foundation, interior brick chimney centre of north slope, centre north double doors (six lights each, seven-light transom) under front-gabled porch with benches, front-gabled projections at both ends of north wall with shingled pediments, double-banked 2/2 windows flanking entry and in wings, south ten single-pane windows in two sets of five. Photos SW/NE/north porch.

## Match decision

nearest 8.1m <=25m assumptive flagged (score 31.9); 22.1x12.7m outline matches school; privies/teacherage not modelled.
Candidate dd5e5659-8758-4ab5-bda5-fc4fcd6bd8a6 v4 score 31.9, dist 8.1m, area 280.9m2, height 4.2881035804748535, evidence ['dist 8.1m']; assumptive flagged (score<34, nearest<=25m).
Anchor = footprint ring vertex-mean (-114.3634915, 42.446564499999994), never the NRHP point [-114.36348567499999, 42.44669512400003].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 3.6 m / total 7.2 m from nomination stories/dimensions and photo proportion.
Wall [0.86, 0.82, 0.74, 1], roof [0.36, 0.3, 0.26, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Paint colour undocumented in B&W; light clapboard from photos. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Both end front-gabled projections and the entry porch now project from the north wall with shingled pediments, porch benches and full double doors with seven-light transom; hip steepened to photo pitch; brick chimney centred on the north slope; rock foundation band; invented end windows removed; north windows plain double-banked 2/2 sash without grid blocks.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: hip roof reduced (ridge 5.85m, eave overhang 0.32m, lighter shingle) so projecting end gables/porch read clear; brick chimney taller to 7.75m on north slope; white baseColorFactor over light clapboard texture (no double-darkening), plain sash accent.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 91000985 — Pleasant Valley School — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/3.0/2.5/3.0/3.5 = 3.0
Verdict: HELD
Largest discrepancy: Front-gabled end projections and entry porch are flush triangles, so the north facade identity is lost.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Long one-story clapboard block, hipped roof, south five-plus-five single-pane windows and north double-banked windows are broadly right and the outline matches the school. But roof pitch/overhang makes a shallow cap, end projections do not project, porch gable/benches/double doors with seven-light transom are tiny, shingled pediments are absent, chimney is cream instead of interior brick on the north slope, rock foundation is a plain base, and single end windows are invented. North windows read as 2x2 grids rather than double-banked 2/2 sash.

## Fix instructions (next round)

- Project both end gables and the porch with shingled pediments, benches and full double-door/transom entry.
- Steepen hip to photo pitch, move brick chimney to centre of north slope, add rock foundation band.
- Remove invented end windows; make north sash plain double-banked 2/2 without grid blocks.

Final scores: 3.5/3.5/3/3/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Overscaled dark hip roof buries the projecting end gables and porch, and the brick chimney is too short against photos.
footprintProblem: none
Final scores: 3.5/3.5/3/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Hip roof still dominates and buries the projecting end gables and entry porch, whose pediments/benches barely read against photos.
footprintProblem: none
