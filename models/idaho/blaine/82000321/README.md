---
nrhp_ref: '82000321'
name: St. Charles of the Valley Catholic Church and Rectory
state: idaho
county: blaine
city: Hailey
address: Pine and S. 1st Sts.
gers_id: a3e13bd1-bc17-4e23-a2cb-218ee6e8a6ca
overture_version: 3
status: finished
held_reason: null
lon: -114.3126722
lat: 43.51748128333333
eave_height_m: 5.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000321
sculpt: sculpt.py
anchor:
  lon: -114.3126722
  lat: 43.51748128333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000214e716605945cc04124e8d43ac24540756671b504945cc04801fd1939c245407d94111700945cc010525cfa3cc245408237a45101945cc092c8e30e40c245401c2444f902945cc0107a36ab3ec24540c368b16f02945cc01ce670523dc24540214e716605945cc04124e8d43ac24540
  bbox:
  - -114.3128296
  - 43.5173676
  - -114.3125055
  - 43.5175799
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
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

# 82000321 — St. Charles of the Valley Catholic Church and Rectory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914 one-and-half-story brick-veneer Gothic church, rectangular plan, partially outset corner tower left of centered entrance, shingled gable roof, four bays deep pointed stained-glass windows alternating stone-capped buttresses, pointed double doorway, tower steeple with crossed gables, tent roof and cross, one-story rear extension; 1925 rectory side by side (not modelled). Photo: view from east.

## Match decision

Chosen named candidate a3e13bd1 'Saint Charles Borromeo Catholic Church' name-sim 0.64 area 227m2; REJECTED nearer unnamed b1501637 (3.4m, 371m2) as rectory/hall-scale block - church identity by name + tower/nave plan. NumCBldg 2 grouping: rectory separate footprint, not modelled here.
Confidence: medium-high (name convergence). Candidate score 29.7, dist 26.4m,
area 227.0m2, Overture height 4.1700029373168945.
Anchor = footprint ring vertex-mean (-114.3126722, 43.51748128333333), never the NRHP point
(-114.31248287499994, 43.51721942900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 30°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.6 m / total 9.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.38, 0.35, 0.33, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Height corrected to documented 9.4 m overall (was 15.6 m): tower 6.7 m with louvered belfry lancets on three faces, crossed gables both axes, four seated corner pinnacles, tent roof and cross capped at 9.4 m; four pointed bays deep made legible both sides with enlarged stained-glass lancets between stone-capped buttresses; rear extension lightened; plain dark glass, wall baseColorFactor. Openings offset from model centre.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 82000321 St. Charles of the Valley Catholic Church and Rectory

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 4
- footprint fit: 3.5
- mean: 3.4

## Verdict
FAIL

## Largest discrepancy
Tower steeple is a plain tent roof with cross, losing crossed gables/pinnacles/louvered belfry in photo; four pointed bays/buttresses reduced, model height 15.6 m vs stated 9.4 m.

## footprintProblem
false — REASSIGNMENT VERIFIED by name: chosen 'Saint Charles Borromeo Catholic Church' over nearer unnamed rectory/hall-scale block is correct in principle; rectory correctly not modelled. Distance 26.4 m keeps footprint at 3.5, not higher.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 3.5
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Height corrected to 9.4 m with crossed gables/pinnacles/louvered belfry and buttressed pointed bays vs stage-3; tower now reads squat against the photo steeple and not all four bays are readable in rotation, but no category regresses below bar.

## footprintProblem
false — REASSIGNMENT VERIFIED by name ('Saint Charles Borromeo Catholic Church'); rectory correctly not modelled. Distance 26.4 m keeps footprint at 3.5.
