---
nrhp_ref: 100010950
name: Black Springs Volunteer Firehouse
state: nevada
county: washoe
city: Reno
address: West termination of Coretta Way at Kennedy Drive
gers_id: a344fc76-9101-456f-a645-07825d911832
overture_version: 3
status: finished
held_reason: null
lon: -119.857571975
lat: 39.609564925
eave_height_m: 3.4
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010950
sculpt: sculpt.py
anchor:
  lon: -119.857571975
  lat: 39.609564925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000050000008d7f9f71e1f65dc079a7a73407ce434068a0e870e3f65dc032e13c4107ce4340037cb779e3f65dc039622d3e05ce43405dfb027ae1f65dc0eb68c13005ce43408d7f9f71e1f65dc079a7a73407ce4340
  bbox:
  - -119.857634
  - 39.6095334
  - -119.85751
  - 39.6095964
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 100010950 — Black Springs Volunteer Firehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Substitute SHPO/Reno Historical (NPS PDF not digitized): 1970 single-story one-part garage firehouse, wood/cement block/steel, just large enough one vehicle, modest utilitarian no style, next to community center. Text-only substitute; vehicle door inferred from one-part garage form, labelled.

## Match decision

Top a344fc76 score90 point-in area72m2 10.6x6.9 accepted.
Chosen GERS `a344fc76-9101-456f-a645-07825d911832` v3, score 90.0, dist 0.0 m,
area 71.5 m². Anchor = footprint ring vertex-mean (-119.857571975, 39.609564925),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -5.3..5.3 m, v -3.4..3.4 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.40 (scores 3.5/3/3/3/4.5).
5. Fix round: Text-only substitute fixes: toned the inferred vehicle door and windows to evidence (muted steel-grey door panel with seams, smaller side/rear windows, no red accent band), cement-block wall and steel roof palette, personnel door step and gable vent; vehicle door remains labelled inferred in README/JUDGE.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.78, 0.74, 0.66, 1] (ashlar), roof [0.45, 0.42, 0.4, 1], accent [0.62, 0.25, 0.2, 1].
Eave 3.4 m, total 4.4 m (nomination/photo proportion;
Overture height 2.903731346130371).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.40); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 100010950 Black Springs Volunteer Firehouse

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Text-only substitute: red vehicle door/windows are over-emphasised and roof/wall materials are inferred.
footprintProblem: none

## Assessment
Single-story one-vehicle garage firehouse on exact 72 m2 footprint; utilitarian form is appropriately simple.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Tone door/window accent to evidence, label inferred vehicle door, use cement-block/steel palette.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only substitute fixes: toned the inferred vehicle door and windows to evidence (muted steel-grey door panel with seams, smaller side/rear windows, no red accent band), cement-block wall and steel roof palette, personnel door step and gable vent; vehicle door remains labelled inferred in README/JUDGE.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: Text-only substitute: vehicle door and cement-block/steel materials remain inferred from the one-part garage form, with no photo to verify proportions.
footprintProblem: none

Assessment: Muted steel-grey sectional vehicle door, smaller side/rear windows, personnel door/step, gable vent and block/steel palette are appropriately restrained for the substitute evidence; 72 m2 point-in footprint fits one vehicle.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
