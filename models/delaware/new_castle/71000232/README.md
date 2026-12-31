---
nrhp_ref: '71000232'
name: Starr House
state: delaware
county: new_castle
city: Wilmington
address: 1310 King St.
gers_id: f1828fd2-81eb-44e8-bdc5-414663f19b0f
overture_version: 1
status: held
lon: -75.54471054545455
lat: 39.748138
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000232
anchor:
  lon: -75.54471054545455
  lat: 39.748138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000dd17867edce252c0675a07acc1df4340420ea551dce252c091aba289c1df4340dd0319a6dbe252c044280010c1df43409c1727bedae252c0439259bdc3df4340b3e08fecdbe252c01e5a1aaec4df43403cad9113dce252c066964e35c4df4340e8667fa0dce252c04edeb6a5c4df4340d69ccdf4dce252c013e0aaa1c3df43401184d0e6dde252c03c45b357c4df4340b233e087dee252c07f82305cc2df4340895e46b1dce252c0d3b4d5f6c0df4340dd17867edce252c0675a07acc1df4340
  bbox:
  - -75.5448322
  - 39.7480763
  - -75.544601
  - 39.7481897
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000232 — Starr House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate. After render
check, plinth slabs were trimmed to footprint blocks (and, for the Court
House, floating cupola-window segments removed), then all stages were
re-saved so stage-3 still equals candidate. Status held, pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Evidence

"2-1/2 story brick house is three windows wide"; "marble belt course between the first and second stories"; "A single dormer provides light in the attic"; summer kitchen NE, rear addition, connected to 1312 (Sec.7); street-elevation Photo p.11 viewed

## Match decision

Top candidate accepted: GERS f1828fd2-81eb-44e8-bdc5-414663f19b0f v1, score 43.9,
dist 15.7 m, area 154.8 m2, Overture name "Jacob Starr House",
evidence ['dist 15.7m', "name-sim 0.79 'Jacob Starr House'"]. Identity confidence: probable-confident for NW block; footprint merges neighbour.
NRHP point [-75.54449250199997, 39.74801722600006] is never the anchor; anchor is the footprint ring
vertex-mean (-75.54471054545455, 39.748138), unverified.
Footprint problem: merged with attached 1312 King St. (SE block modelled as massing only, flagged not NRHP).

## Model / stages / heights

1. Massing: NW three-bay Starr block, door at NW bay, marble belt course, single front dormer, gable roof; attached 1312 block as lower recessed massing to fill merged footprint.
2. Openings/features: doors/windows/bays per Section 7 and photos above.
3. Materials/refinement: palette/texture, trim bands, columns/chimneys/
   dormers/balustrades as documented in `sculpt.py`.

Eave 6.8 m, total 10.2 m (see height note in `sculpt.py`).

## Uncertainties

1310/1312 split at u=0.8 inferred from stepped footprint + photo; summer-kitchen/rear-addition split not separable in footprint; rear openings inferred.

## Stage 5 fix (2026-12-31)
Judge largest discrepancy: attached 1312 King St. modelled with near-equal prominence to 1310, diluting Starr House identity, blank gable/side walls. Fix: 1312 lowered (eave 6.4->5.8 m, ridge 9.2->8.2 m, chimney lowered, windows re-fitted) and kept plain; Starr identity detail added per Sec.7/photo -- shutters and marble sills/voussoir lintels on all front windows, marble door surround, single dormer and belt course retained, none of it on 1312; blank walls filled with regular bays only (Starr west side two bays x two floors + gable attic window, 1312 east/rear regular windows). Regression: three-window front rhythm unchanged, no invented ornament, footprint/GERS/anchor unchanged. Render checked vs street photo: 1310 now dominant, side/gable no longer blank. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 71000232 (NJ8, separate critical judge, did not sculpt)

Final scores: 3.0/3.0/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Attached 1312 King St. is modelled with near-equal prominence to 1310, diluting the Starr House identity, with blank gable/side walls in render.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps), against cached NPS nomination text/photos in cache-NC5 and a fresh render of candidate.gltf (judge-scratch-NJ8/71000232.png).

Identity confidence: probable-confident for NW 1310 block (named Jacob Starr House, 15.7 m); footprint merges neighbour. Massing/roof 3.0: 2.5-storey gabled NW block plus attached SE block fills footprint, but both read as twin houses and summer-kitchen/rear addition are not separable. Openings/bays 3.0: front three-window width with door at NW bay matches street photo; side/rear elevations blank or sparse in render. Features 3.0: single front dormer and marble belt course coded; shutters, marble voussoirs/sills and door surround detail absent/weak. Materials/color 3.5: brick palette/texture appropriate. Footprint fit 2.5: merged with 1312, split inferred. Below pass bar.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Attached 1312 King St. still reads as a near-twin block in render and the 1310/1312 footprint split (with summer kitchen/rear addition) remains inferred, not separable.
footprintProblem: merged
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); fresh render judge-scratch-NR6/71000232.png vs cache-NC5 street-elevation photo p.11 and text. Stage-5 fix addressed the prior largest discrepancy in code: 1312 lowered/plain, Starr front shutters, marble sills/lintels, door surround, single dormer and belt course retained, blank side/gable walls given regular bays — but render angle still shows twin-like massing and sparse side windows. Massing/roof 3.5, openings/bays 3.5 (three-window front, door at NW bay, regular side bays), features 3.5 (dormer/belt course/marble detail), materials/color 3.5 (brick palette), footprint fit 2.5 (merged with 1312, split inferred). No regression in front rhythm, no invented ornament; identity probable-confident for NW 1310 block (named Jacob Starr House, 15.7 m). Below pass bar (mean <3.5, footprint <3).
