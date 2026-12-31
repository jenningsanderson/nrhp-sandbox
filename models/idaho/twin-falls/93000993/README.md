---
nrhp_ref: '93000993'
name: Peck, D. H., House
state: idaho
county: twin-falls
city: Twin Falls
address: 207 E. 8th Ave.
gers_id: 014a9b0b-03f1-4ece-aa45-7bd0c1763aba
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.46190605
lat: 42.5597652
eave_height_m: 4.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000993
sculpt: sculpt.py
anchor:
  lon: -114.46190605
  lat: 42.5597652
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d43208628f9d5cc0f7c6b546a94745404aa24dc4919d5cc05efaf25da5474540b616c15a909d5cc065a9f57ea347454040a77bf88d9d5cc0fe75b867a7474540d43208628f9d5cc0f7c6b546a9474540
  bbox:
  - -114.4620219
  - 42.559677
  - -114.4617902
  - 42.5598534
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000993 — Peck, D. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story weatherboard Dutch Colonial Revival, front-facing gambrel extending first-to-attic stories in one plane, cornice returns at breaks, paired shuttered attic windows, broad 1/1 second-story sash, large arched first-story entry with cut-aways forming integrated porch, north two gable dormers (larger paired sash, smaller single) over three-sided bay, south similar minus smaller dormer, rear enclosed porch/balcony with canopy, wood-shingle roof. Photos west/east/north.

## Match decision

score 35.6 (>=34), dist 4.4m, 168.5m2; frame 9.4 wide x 17.8 deep, house inset in depth.
Candidate 014a9b0b-03f1-4ece-aa45-7bd0c1763aba v4 score 35.6, dist 4.4m, area 168.5m2, height None, evidence ['dist 4.4m']; score>=34.
Anchor = footprint ring vertex-mean (-114.46190605, 42.5597652), never the NRHP point [-114.46202624699998, 42.55968314900008].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -42.1deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 4.2 m / total 9.0 m from nomination stories/dimensions and photo proportion.
Wall [0.8, 0.74, 0.64, 1], roof [0.4, 0.34, 0.29, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Shutters/lead muntins simplified; rear balcony enclosed form simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

True front gambrel rebuilt in one plane with lower/upper pitches, breaks, cornice returns/soffits, shuttered paired attic sash and plain broad 1/1 sash; arched integrated porch carved as a recessed arch with door, side light and cut-away side openings, no grid muntins; N/S gable dormers project from the gambrel slopes (larger paired, smaller single north); three-sided bays carry sash on three faces; rear enclosed porch/balcony closed with windows, rail and supported canopy. Depth outline remains footprintProblem too-big; house inset.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 93000993 — Peck, D. H., House — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 2.5/2.5/2.0/3.0/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Front gambrel is a plain gable prism and the arched integrated porch is a black grid with no recess or cut-aways.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

The defining front-facing gambrel extending first-to-attic in one plane, cornice returns at the breaks, paired shuttered attic windows and broad 1/1 second-story sash are not modelled: front is a flat gable wall with grid windows. Side dormers are flush triangles, three-sided bays are square boxes with one window, rear enclosed porch/balcony is blank slabs with a white gap/hole, and the house is inset in an oversize depth outline (FP capped). Weatherboard/shingle colours are plausible only.

## Fix instructions (next round)

- Rebuild true gambrel front in one plane with breaks, returns/soffits, shuttered paired attic sash and plain broad 1/1.
- Carve arched entry/integrated porch with cut-aways; no grid muntins.
- Project N/S gable dormers (larger paired, smaller single north) and three-sided bays with three sash; close rear wall gap.

Final scores: 3/3/3/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Arched integrated porch is a solid black arch with no recessed door/cut-aways and gambrel roof planes warp; depth outline caps footprint fit.
footprintProblem: too-big
