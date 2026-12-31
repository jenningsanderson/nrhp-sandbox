---
nrhp_ref: 11000255
name: Galena Creek Schoolhouse
state: nevada
county: washoe
city: Reno
address: 16000 Callahan Rd.
gers_id: 7f71f7bf-05f3-483c-b629-98eb1044daad
overture_version: 1
status: finished
held_reason: null
lon: -119.81775456
lat: 39.36079108
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000255
sculpt: sculpt.py
anchor:
  lon: -119.81775456
  lat: 39.36079108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000b00000081446ee154f45dc0249232f32eae4340c2eb449355f45dc00c5064f72eae43407509e29755f45dc09447dc0830ae434057bf886c56f45dc076001f1730ae434003c12d6956f45dc07d957cec2eae4340a41419c256f45dc07d957cec2eae43405d37a5bc56f45dc02a55a2ec2dae4340c88ed7cd56f45dc054d44fee2dae434098f331c456f45dc025fac6212cae4340abda24f554f45dc078f821252cae434081446ee154f45dc0249232f32eae4340
  bbox:
  - -119.8177981
  - 39.3607218
  - -119.8176807
  - 39.3608426
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 11000255 — Galena Creek Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1940 WPA stone school 841sqft cross-gable L plan gables near front north, main E-W front east, short north wing cloakroom/toilet, stone chimney junction near peak, medium main gable steeper wing composition shingles slight eaves, board-batten gable ends metal vents, entry east offset stone steps, small windows stone sills, 14ft bank four 6/6 windows south. Photos PDF not digitized: text-only.

## Match decision

Top 7f71f7bf score59.3 dist1.7m area109m2 name Galena Creek Historic Schoolhouse accepted.
Chosen GERS `7f71f7bf-05f3-483c-b629-98eb1044daad` v1, score 59.3, dist 1.7 m,
area 109.4 m². Anchor = footprint ring vertex-mean (-119.81775456, 39.36079108),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -5..5 m, v -6.4..6.4 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.40 (scores 3.5/3/3/3.5/4).
5. Fix round: Text-only fixes: removed floating opening fragments at the rear notch (front windows now only on the north-wing front face), board-and-batten gable ends with vertical battens and metal disc vents on main and wing gables, stone sills under the south window bank and east windows, and wider stone entry steps with cheek walls.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.58, 0.5, 0.4, 1] (stone), roof [0.36, 0.33, 0.3, 1], accent [0.66, 0.57, 0.46, 1].
Eave 3.7 m, total 6.3 m (nomination/photo proportion;
Overture height None).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.40); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 11000255 Galena Creek Schoolhouse

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Detached/floating opening fragments at the rear notch; board-and-batten gable ends and metal vents absent.
footprintProblem: none

## Assessment
Text-only stone WPA school, L cross-gable plan, junction chimney, offset east entry and south 6/6 windows present; named footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Remove floating openings, add gable-end boards/vents and stone sills/steps.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only fixes: removed floating opening fragments at the rear notch (front windows now only on the north-wing front face), board-and-batten gable ends with vertical battens and metal disc vents on main and wing gables, stone sills under the south window bank and east windows, and wider stone entry steps with cheek walls.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Text-only: board-and-batten gable ends and metal vents read weakly and the stone chimney is plain, though no photo exists to verify.
footprintProblem: none

Assessment: Cross-gable L plan with north wing, south bank of four windows with stone sills, east entry with wide stone steps/cheek walls, junction chimney and rubble-stone palette follow Section 7; floating stage-3 fragments removed.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
