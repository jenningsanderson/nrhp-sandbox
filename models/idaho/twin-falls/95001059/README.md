---
nrhp_ref: '95001059'
name: Twin Falls Milling and Elevator Company Warehouse
state: idaho
county: twin-falls
city: Twin Falls
address: 516 Second St. S.
gers_id: 692737a6-8df3-4cf6-9e44-ba516ede6c58
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.472962075
lat: 42.5520962875
eave_height_m: 10.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001059
sculpt: sculpt.py
anchor:
  lon: -114.472962075
  lat: 42.5520962875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000026fbe769409e5cc0ddd49bacac4645402bc9f08e429e5cc09a07b0c8af4645408a58c4b0439e5cc071602816ae4645403c73c57b449e5cc0830d993caf46454070bf3225489e5cc0444a58c0a9464540b8883952479e5cc0a4e2ff8ea8464540704c05cb479e5cc00f3dced9a7464540719af4ad459e5cc0768478c9a446454026fbe769409e5cc0ddd49bacac464540
  bbox:
  - -114.4731534
  - 42.5519039
  - -114.4726815
  - 42.5522395
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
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

# 95001059 — Twin Falls Milling and Elevator Company Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914 brick warehouse 50x120ft, ~46ft high: basement + two floors + gable-roofed frame shed third story 25x25ft corrugated metal, NW rear second story stucco, slight-pitch gable obscured by stepped parapets NW/SE, concrete loading dock full SE wall, minimal fenestration, double doors 6.5ft (three SE, two SW, one NE, one NW) with five-light transoms, checkerboard corbelling/stepped courses, soldier-course lintels, brick pilaster bays. Photos SE/SW/NW; round tanks behind are separate.

## Match decision

score 61.7, name-sim 1.00, dist 3.3m; 705.8m2 outline wider than documented 15.2m and notched by tanks, warehouse inset to documented width, tanks not modelled.
Candidate 692737a6-8df3-4cf6-9e44-ba516ede6c58 v2 score 61.7, dist 3.3m, area 705.8m2, height 5.917835712432861, evidence ['dist 3.3m', "name-sim 1.00 'Twin Falls Milling and Elevator Company Warehouse'"]; score>=34.
Anchor = footprint ring vertex-mean (-114.472962075, 42.5520962875), never the NRHP point [-114.47293768599997, 42.551910048000025].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 45.3deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 10.6 m / total 14.6 m from nomination stories/dimensions and photo proportion.
Wall [0.66, 0.48, 0.36, 1], roof [0.42, 0.38, 0.34, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Storage tanks not modelled; removed sash shown as plain openings per photos. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Third-story shed modelled as a distinct 25x25 ft frame/corrugated-metal story with its own gable, door and windows; slight-pitch main gable hidden behind stepped NW/SE parapets with coping; brick pilaster bays on all walls except rear, checkerboard corbelling and stepped courses at the wall head, soldier-course and heavy concrete lintels; plain double doors with five-light transoms at documented counts; brick deepened from salmon-orange; tanks excluded. Outline wider/notched by tanks remains footprintProblem too-big; warehouse inset to documented 50x120 ft.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 95001059 — Twin Falls Milling and Elevator Company Warehouse — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 2.5/3.0/2.0/2.5/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Third-story 25x25 ft corrugated shed is a low band/chevron on the roof and stepped parapets/pilaster bays are absent.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Long brick warehouse, SE loading dock strip, door counts (3 SE/2 SW/1 NE/1 NW) and NW stucco second story are indicated, but the outline is wider than the documented 50x120 ft and notched by tanks (FP capped). Slight-pitch gable is exposed as huge roof planes at the ends instead of being obscured by stepped NW/SE parapets, checkerboard corbelling/stepped courses, soldier-course lintels and brick pilaster bays are missing, windows are tiny slits, doors are grids without five-light transoms, and brick is salmon-orange.

## Fix instructions (next round)

- Model shed as a distinct 25x25 ft frame/corrugated-metal third story; hide gable behind stepped parapets.
- Add pilaster bays, corbelling/stepped courses and soldier/heavy concrete lintels; plain double doors with transoms.
- Deepen brick colour; keep tanks out and record footprintProblem too-big.

Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Main gable remains exposed at the ends instead of hidden by stepped parapets, and pilaster/corbelling detail is faint; tank-notched outline caps footprint fit.
footprintProblem: too-big
