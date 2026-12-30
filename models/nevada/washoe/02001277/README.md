---
nrhp_ref: 524991
name: Nichols, Mary Lee, School
state: nevada
county: washoe
city: Sparks
address: 400-406 Pyramid Way
gers_id: 468977a5-8e9e-45cc-afe4-d170bfa3c709
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7524177
lat: 39.5373359
eave_height_m: 3.8
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001277
sculpt: sculpt.py
anchor:
  lon: -119.7524177
  lat: 39.5373359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000a0000003a7d981826f05dc0dde05520c4c44340b7e3970b26f05dc028806264c9c4434058c4550a26f05dc09f82b2dfc9c44340e619452028f05dc0c2fc70ebc9c44340b079b02028f05dc0bd9b5dadc9c44340eb353d2828f05dc02f1bf8acc6c44340d9999da028f05dc0ee597cafc6c4434039b9dfa128f05dc0838f1c44c6c44340b636e8a628f05dc0e9184630c4c443403a7d981826f05dc0dde05520c4c44340
  bbox:
  - -119.7524812
  - 39.5372353
  - -119.7523218
  - 39.5374121
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-small
---

# 02001277 — Nichols, Mary Lee, School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1917+1920 school 3,634sqft, red brick painted white, sill course, entrance bay bracketed by side bays stepped parapets flat roofs behind, low hipped composition roof wide eaves, roof extensions on brackets over doors, 1/1 sash singly/triples segmental arches. Photo1 long white school, stepped parapet bays.

## Match decision

Top 468977a5 score36.6 dist3.4m area234m2, score>=34 accepted; smaller than 338m2 stated (parapet bays modelled within).
Chosen GERS `468977a5-8e9e-45cc-afe4-d170bfa3c709` v3, score 36.6, dist 3.4 m,
area 234.1 m². Anchor = footprint ring vertex-mean (-119.7524177, 39.5373359),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -9.5..9.5 m, v -6.5..6.5 m
   at 89°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.10 (scores 3/3.5/3/3/3).
5. Fix round: Lowered/clarified the hip roof (ridge 5.6 to 5.35 m, tighter inset, wide eave soffit slab so planes read), rebuilt stepped-parapet bays as solid capped front bays with flat roofs behind the parapet steps (no roof holes), segmental-arch sash in the bays, and muted the window accent from red to weathered sash grey.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.88, 0.85, 0.8, 1] (brick), roof [0.3, 0.27, 0.25, 1], accent [0.55, 0.3, 0.22, 1].
Eave 3.8 m, total 5.6 m (nomination/photo proportion;
Overture height 3.5543181896209717).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.10); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 02001277 Nichols, Mary Lee, School

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Low hipped roof reads as a huge flat slab and stepped-parapet bays form odd roof holes at the ends.
footprintProblem: too-small

## Assessment
Long white-painted brick school, entrance/side bays, stepped parapets and regular sash present; 234 m2 footprint is smaller than stated 338 m2.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Lower/clarify hip planes and wide eaves, rebuild parapet bays as solid front bays, tone window accent.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Lowered/clarified the hip roof (ridge 5.6 to 5.35 m, tighter inset, wide eave soffit slab so planes read), rebuilt stepped-parapet bays as solid capped front bays with flat roofs behind the parapet steps (no roof holes), segmental-arch sash in the bays, and muted the window accent from red to weathered sash grey.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Low hipped roof still reads as a huge flat slab and the stepped-parapet bays sit as recesses/holes in it; 234 m2 footprint is smaller than the stated 338 m2 school.
footprintProblem: too-small

Assessment: Solid capped parapet bays with segmental-arch sash, wide eave soffit and muted sash accent improve on stage 3; white-painted brick palette and long school massing match Photo 1.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
