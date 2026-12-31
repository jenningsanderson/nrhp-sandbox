---
nrhp_ref: '72000687'
name: George, James Z., Law Office
state: mississippi
county: carroll
city: Carrollton
address: Washington St. between Lexington and Green Sts.
gers_id: 9784c695-ca27-4203-bed9-1043bf643d56
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.9192169
lat: 33.5083873
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000687
sculpt: sculpt.py
anchor:
  lon: -89.9192169
  lat: 33.5083873
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e548440d37a56c0487c389215c1404075adbd4fd57a56c07e05c47f15c14040e6f2d544d57a56c06873412212c140402e5d1cf0d47a56c0bb719c2512c140406f1e98edd47a56c04513286211c14040edcc4e50d47a56c0c290306711c1404040cba953d47a56c0bb9fae4912c1404058b4ef40d37a56c05664744012c140408e548440d37a56c0487c389215c14040
  bbox:
  - -89.9192695
  - 33.508343
  - -89.9191438
  - 33.5084708
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000687 — George, James Z., Law Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; merged footprint, adjoining bank not modeled. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1-story clapboard/matched-boarding white law office 22x34 ft, steep rear roof slope (saltbox profile); portico with heavily molded triangular pediment on 2 square wood columns on 3-ft plinths; pair of 9/9 windows flanking front door with 3-pane transom; west elevation cornice return; rear door + small projecting roof, 2 rear windows; adjoining contemporary similar building (first bank) shares wall/pilaster juncture. Text+Photos PDF read/viewed.

## Match decision

Top candidate 54181812 is Carroll County Courthouse, explicitly rejected. 9784c695 (138 m2, OSM, 11.7x14.1 m) is the merged office+bank pair; model is western 6.7x10.4 m unit only, bank not modeled, anchor unverified. Chosen GERS `9784c695-ca27-4203-bed9-1043bf643d56` v1 (Overture 2026-12-16.0,
sources ['OpenStreetMap'], footprint area 138 m2). Anchor is the
footprint ring vertex-mean (-89.9192169, 33.5083873),
verified: false.

## Model

Frame u 6.7 m at 180 deg, v depth 10.4 m, principal facade
at +v. Eave 3.4 m, total 5.6 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.94, 0.93, 0.89, 1],
roof [0.45, 0.44, 0.43, 1], accent [0.3, 0.32, 0.3, 1], texture clapboard.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: roof reprofiled to saltbox (steep front, long shallow rear slope, asymmetric gable ends); paired 9/9 front windows + 3-pane transom legible; molded pediment on 2 square columns/3-ft plinths; rear door roof attached + 2 rear windows; west cornice return. Merged office+bank footprint, bank excluded, anchor unverified. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 72000687 George, James Z., Law Office (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Roof is a symmetric gable, not the steep-rear-slope saltbox profile; front pair of 9/9 windows flanking door is not legible (one side blank in renders). Merged office+bank footprint, bank correctly excluded but anchor unverified.
footprintProblem: merged

## Fixes required
1. Reprofile roof to saltbox; restore paired 9/9 front windows + 3-pane transom.
2. Heavily molded pediment on 2 square columns/3-ft plinths; rear door/small roof + 2 rear windows; cornice return west.

## Regression / detail pass
Openings regular, no regression. Stage tris 22/174/308, candidate=stage-3. Detail: columns square per text (photo slender round reading noted, text governs).

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged office+bank footprint (bank correctly excluded, anchor unverified) caps fit; saltbox profile, paired 9/9 front windows/transom and molded pediment on square columns/plinth are now legible, portico ornament slightly overworked.
footprintProblem: merged

Regression / detail pass: No regression: openings regular, rear door roof attached with 2 rear windows, west cornice return present.
