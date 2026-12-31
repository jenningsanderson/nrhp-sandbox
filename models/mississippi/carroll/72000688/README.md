---
nrhp_ref: '72000688'
name: Merrill's Store
state: mississippi
county: carroll
city: Carrollton
address: Jackson and Lexington Sts.
gers_id: 35d230dd-b135-48f1-9202-c7bcd2deb562
overture_version: 2
status: finished
held_reason: null
lon: -89.9194536
lat: 33.5073188
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000688
sculpt: sculpt.py
anchor:
  lon: -89.9194536
  lat: 33.5073188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7743282d77a56c04e8061f9f3c040403efe1c30d97a56c03c4382f3f3c0404079a3a025d97a56c01025b5abebc0404038ba4a77d77a56c0226294b1ebc04040c7743282d77a56c04e8061f9f3c04040
  bbox:
  - -89.9195061
  - 33.5071921
  - -89.919401
  - 33.5074455
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000688 — Merrill's Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

2-story common-bond brick store ~24 ft frontage x ~90 ft depth; facade 3 sets of double doorways (center stepped), tin sidewalk roof/awning on 4 chamfered wood posts, 2nd-floor pair of windows with arched voussoir headers, brick corbels/molding/recessed panels/dentiled cornice raised parapet; east side window+door 1st, 5 windows 2nd (rear 2 bricked); west side windows + large transomed loading doorway, 5 symmetric 9/6 windows 2nd; rear door each level, 2 windows flanking upper door, iron grille vent, anchor irons; 2 side chimneys. Text+Photos PDF read/viewed.

## Match decision

35d230dd score 43.5, 13.7 m, named 'Merrill Museum' name-sim 0.69; outline 9.8x28.0 m matches 7.3x27.4 m store + sidewalk awning. Chosen GERS `35d230dd-b135-48f1-9202-c7bcd2deb562` v2 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 266 m2). Anchor is the
footprint ring vertex-mean (-89.9194536, 33.5073188),
verified: true.

## Model

Frame u 7.3 m at 0 deg, v depth 27.4 m, principal facade
at +v. Eave 7.4 m, total 8.2 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.55, 0.32, 0.26, 1],
roof [0.5, 0.5, 0.52, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: openings dark-glazed (3 double doorways, center stepped; arched-header 2nd-floor pair); raised parapet with dentiled cornice/corbels/recessed panels, flat roof hidden behind parapet; side/rear counts per Sec.7 incl. bricked rear pair; anchor irons/vent; tin awning on 4 chamfered posts. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 72000688 Merrill's Store (Carroll County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Facade/side openings are solid cream panels, not dark double doorways/windows; raised parapet with dentiled cornice/corbels/recessed panels missing, flat roof exposed. Massing/awning otherwise close to 24x90 ft store.
footprintProblem: none

## Fixes required
1. Dark-glaze 3 double doorways (center stepped) and arched-header 2nd-floor pair; side/rear window counts per Sec.7 incl. bricked rear pair.
2. Add parapet/cornice/corbels, hide roof, anchor irons/vent; keep tin awning on 4 chamfered posts.

## Regression / detail pass
Bay rhythm regular along long sides; cream-panel openings are the detail defect, not irregularity. Stage tris 56/624/1010, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Raised parapet/dentiled cornice still reads lower and plainer than photo and awning posts are thin; dark-glazed triple double doorways, arched 2nd-floor pair, side/rear counts incl. bricked pair and tin awning now match Sec.7.
footprintProblem: none

Regression / detail pass: No regression: bay rhythm regular along long sides, flat roof hidden behind parapet; anchor irons/vent present.
