---
nrhp_ref: 01000979
name: Riggins Motel
state: idaho
county: idaho
city: Riggins
address: 615 S ID 95
gers_id: 3e487e4b-bdd0-40ec-97a8-e4e83f4bb685
overture_version: 1
status: finished
held_reason: null
lon: -116.318121425
lat: 45.4180395
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000979
sculpt: sculpt.py
anchor:
  lon: -116.318121425
  lat: 45.4180395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a085adc5a145dc04647cdb282b546402a841fe65c145dc0c30655b483b54640a78b5e575d145dc064a82ff081b54640d16f044e5b145dc0e8e8a7ee80b546408a085adc5a145dc04647cdb282b54640
  bbox:
  - -116.3181971
  - 45.4179972
  - -116.3180457
  - 45.4180818
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000979 — Riggins Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Riggins Motel complex: two cottages + three multi-unit sections (18 rooms) U-drive; matched footprint is cottage #613 (1946, ~35x20ft, square side-gabled, lean-tos south+west, brick chimney centred in gable, east facade symmetrical central door flanked by casement windows of four horizontal lights, fixed windows N/S, small gabled porch roof, exposed rafters, decorative verge boards, vertical tongue-and-groove gable siding with scalloped border, shiplap/aluminum siding, asphalt roof). Photos #617/#615/#613.

## Match decision

score 90 point-in-footprint, 65.1m2 = documented #613 footprint exactly; one-of-several contributing buildings, only matched cottage modelled.
Candidate 3e487e4b-bdd0-40ec-97a8-e4e83f4bb685 v1 score 90.0, dist 0.0m, area 65.1m2, height None, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-116.318121425, 45.4180395), never the NRHP point [-116.31808753399997, 45.41801558900005].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -19.2deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 3.1 m / total 5.9 m from nomination stories/dimensions and photo proportion.
Wall [0.88, 0.84, 0.76, 1], roof [0.4, 0.36, 0.32, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Other motel sections/sign not modelled (separate footprints); deck addition omitted. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Casement and fixed windows rebuilt with four horizontal lights and wood trim; brick chimney centred in the gable; decorative verge boards, exposed rafter tails and vertical tongue-and-groove gable siding band with scalloped border; porch gable thickened with bargeboards and posts; north/south fixed-window counts kept to the photographed cottage #613 only. Wider motel complex remains footprintProblem one-of-several.

footprintProblem: one-of-several
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 01000979 — Riggins Motel — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.0/3.0/3.0/4.0 = 3.3
Verdict: HELD
Largest discrepancy: Casement windows of four horizontal lights render as two-pane blocks and the brick chimney is cream.
footprintProblem: one-of-several

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Cottage #613 only: square side-gabled form, lean-tos south/west, symmetrical east facade with central door, small gabled porch roof and exact cottage footprint are good; the wider motel complex is correctly not modelled, hence one-of-several. But four-horizontal-light casements/fixed windows lose their sash pattern, exposed rafters, decorative verge boards and vertical tongue-and-groove gable siding with scalloped border are absent, porch roof is a thin slab, chimney is cream instead of brick centred in the gable, and north/south window counts look invented.

## Fix instructions (next round)

- Four horizontal lights per casement/fixed window with wood trim; brick chimney.
- Add verge boards, exposed rafter tails and vertical gable siding band; thicken porch gable with bargeboards.
- Verify N/S fixed-window counts against photos before keeping them.

Final scores: 3.5/3.5/3/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: Exposed-rafter/verge detail renders as stray blocks on the roof slopes, though cottage identity and four-light casements now read.
footprintProblem: one-of-several
