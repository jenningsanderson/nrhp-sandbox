---
nrhp_ref: 787272
name: Garvey, Luella, House
state: nevada
county: washoe
city: Reno
address: 589-599 California Ave.
gers_id: 7778bf61-b621-4e46-a3bf-2bc9d5dd5330
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81986676000001
lat: 39.520320388
eave_height_m: 3.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001510
sculpt: sculpt.py
anchor:
  lon: -119.81986676000001
  lat: 39.520320388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000020000001a0000002ced79a37bf45dc0bcd9d59a9cc243402ced79a37bf45dc063c21ec99bc24340de7aa8c87cf45dc063c21ec99bc24340c01ce2c47cf45dc00bdfb18e99c24340a96d1ee27af45dc011e4a08499c24340a96d1ee27af45dc01e98929b97c243408ce145ba7af45dc01e98929b97c243408ce145ba7af45dc0ae44454195c24340da2b3de477f45dc0ae44454195c24340da2b3de477f45dc09cbfaecb95c243406ad2b71677f45dc09cbfaecb95c243406ad2b71677f45dc01e98929b97c24340e7c589af76f45dc01e98929b97c24340e7c589af76f45dc07cf6b75f99c24340c390e6d976f45dc07cf6b75f99c24340c390e6d976f45dc02ee3a6069ac243402f8f90dc75f45dc02ee3a6069ac243402f8f90dc75f45dc086f425659cc24340dbd5500f76f45dc086f425659cc24340dbd5500f76f45dc05c5bd3179dc24340e61e12be77f45dc05c5bd3179dc24340e61e12be77f45dc075d1ebaa9bc243400f98874c79f45dc075d1ebaa9bc243400f98874c79f45dc01b6c45f69cc24340bb09be697af45dc0bcd9d59a9cc243402ced79a37bf45dc0bcd9d59a9cc243400500000015f99a8a79f45dc0c4f06cea97c2434015f99a8a79f45dc0c4a8b57a98c24340d4b0845a78f45dc0c4a8b57a98c24340d4b0845a78f45dc0c4f06cea97c2434015f99a8a79f45dc0c4f06cea97c24340
  bbox:
  - -119.8201162
  - 39.5201799
  - -119.8196937
  - 39.5204191
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: wrong-shape
---

# 03001510 — Garvey, Luella, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Garvey House compound plan open patio, L from street, west wing, SE rear servants wing, small 1-story projection west end of 2-story wing, front south 1-story, north/west 2-story, complex gabled composition roof brick chimney, brick lower/board-and-batten upper, open balcony iron railing, recessed loggia iron panels, French Regency window, divided lights. Photo1 low house behind trees/fence.

## Match decision

Top 7778bf61 score35.1 dist4.9m area620m2 score>=34; compound footprint, wings+patio modelled inside, flagged complex.
Chosen GERS `7778bf61-b621-4e46-a3bf-2bc9d5dd5330` v4, score 35.1, dist 4.9 m,
area 620.0 m². Anchor = footprint ring vertex-mean (-119.81986676000001, 39.520320388),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -17..14 m, v -12..11 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 2.80 (scores 3/2.5/2.5/3/3).
5. Fix round: Differentiated wings clearly (south front wing lowered to a 1-story eave/ridge, west/north wing kept 2-story), brick-lower/board-and-batten-upper bands with vertical battens on south and west wings, open balcony with columns, three-sided iron rail and French doors, recessed loggia framed by columns/entablature with arched iron-panel openings, and taller divided-light/French Regency openings.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.72, 0.62, 0.5, 1] (brick), roof [0.34, 0.29, 0.25, 1], accent [0.5, 0.28, 0.2, 1].
Eave 3.6 m, total 7.4 m (nomination/photo proportion;
Overture height 4.878674507141113).

## Gaps / judge

Stage-3 independent judge HELD (mean 2.80); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 03001510 Garvey, Luella, House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Open balcony, recessed loggia and brick-lower/board-and-batten-upper distinction absent; wing heights do not clearly give 1-story south vs 2-story north/west.
footprintProblem: wrong-shape

## Assessment
Compound U/patio plan with west and servants wings is modelled inside the 620 m2 complex footprint, but identity features are thin.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Differentiate wing heights/materials, add balcony/loggia ironwork and French Regency/divided-light openings.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Differentiated wings clearly (south front wing lowered to a 1-story eave/ridge, west/north wing kept 2-story), brick-lower/board-and-batten-upper bands with vertical battens on south and west wings, open balcony with columns, three-sided iron rail and French doors, recessed loggia framed by columns/entablature with arched iron-panel openings, and taller divided-light/French Regency openings.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3.5/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Compound wings remain disjoint blocks around the patio, balcony/loggia read as pale lattice patches, and openings are sparse against the divided-light/French Regency evidence.
footprintProblem: wrong-shape

Assessment: 1-story south vs 2-story north/west wings, brick-lower/board-and-batten-upper bands, open balcony and recessed loggia with arched iron panels are now present in the 620 m2 compound footprint.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
