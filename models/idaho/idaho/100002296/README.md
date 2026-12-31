---
nrhp_ref: '100002296'
name: Salmon Mountain Lookout
state: idaho
county: idaho
city: Darby (MT)
address: Salmon Mtn., West Fork District, Bitterroot NF
gers_id: 565417a7-b90e-4be0-a310-924db6e2f5be
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.8367427
lat: 45.616932575
eave_height_m: 3.9
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002296
sculpt: sculpt.py
anchor:
  lon: -114.8367427
  lat: 45.616932575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007cdc6dcd8cb55cc0ecad3720f8ce46404c55359c8db55cc03474a213f8ce4640dbf813958db55cc02828452bf7ce46400b804cc68cb55cc04ca20337f7ce46407cdc6dcd8cb55cc0ecad3720f8ce4640
  bbox:
  - -114.8367682
  - 45.616918
  - -114.8367172
  - 45.6169472
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002296 — Salmon Mountain Lookout

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936-pattern L-4 lookout: 14x14ft cab pyramidal cedar-shingle roof on mortared stone foundation, short stairs east end of north wall to catwalk, two-rail catwalk diagonal bracing S/W/N, drop siding lower cab, stove pipe south slope, entry north end of east wall (4-light door), four 4-light windows south of entry, other three walls five 4-light windows each, centre casement, flagpole NE corner. Photos in Text PDF.

## Match decision

score 79.5, name-sim 1.00, dist 0.5m but outline only 11.8m2 (3.9x3.1m) vs documented 4.27m cab + catwalk; cab modelled at documented size centred on anchor, flagged too-small.
Candidate 565417a7-b90e-4be0-a310-924db6e2f5be v1 score 79.5, dist 0.5m, area 11.8m2, height None, evidence ['dist 0.5m', "name-sim 1.00 'Salmon Mountain Lookout'", 'house-number in building name']; score>=34.
Anchor = footprint ring vertex-mean (-114.8367427, 45.616932575), never the NRHP point [-114.836773, 45.61692800000003].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 3.9 m / total 5.9 m from nomination stories/dimensions and photo proportion.
Wall [0.76, 0.7, 0.58, 1], roof [0.44, 0.36, 0.28, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Outhouse/shed/flagpole not modelled; outline undersized. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

White cab and light cedar pyramidal roof on a dark mortared-stone foundation with coursing and joints, apex cube removed; four-light door separated from the four east windows, five four-light windows on other walls; north stairs attached to the catwalk with stringers; NE flagpole added; two-rail railing with diagonal bracing. Outline remains footprintProblem too-small; cab at documented 14x14 ft.

footprintProblem: too-small
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 100002296 — Salmon Mountain Lookout — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.0/3.0/2.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Mortared stone foundation is a smooth cream slab and entry door merges into the window band; stairs float detached.
footprintProblem: too-small

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

14x14 ft cab, pyramidal roof, catwalk, five windows per wall and four plus entry on the east wall are present at documented cab size, but the outline is only 11.8 m2 (FP capped). Photos show white cab and light shingle roof on dark mortared stone; model is tan/brown on a smooth cream box, four-light sash are two-row grids, door is an oversized black merge with windows, short north stairs are detached floating treads, flagpole at NE corner is absent, railing lacks diagonal bracing, and a cream cube caps the apex.

## Fix instructions (next round)

- White cab, light cedar roof, dark mortared-stone foundation texture/colour; remove apex cube.
- Separate 4-light door from four windows; attach north stairs to catwalk; add NE flagpole.
- Two-rail railing with S/W/N diagonal bracing; record footprintProblem too-small.

Final scores: 3.5/2.5/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Four-light windows are dense vertical barcode stripes and stone foundation reads as dark fence-post banding; outline caps footprint fit.
footprintProblem: too-small
