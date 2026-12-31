---
nrhp_ref: '15000026'
name: Immanuel Lutheran Church
state: new-mexico
county: colfax
city: Springer
address: 307 Summit Ave.
gers_id: 95b37f71-edd6-470f-a0c7-545f33c7817f
overture_version: 3
status: finished
held_reason: null
lon: -104.59186245
lat: 36.36011417
eave_height_m: 3.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000026
sculpt: sculpt.py
anchor:
  lon: -104.59186245
  lat: 36.36011417
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ab6dd454e0255ac0e27c4512182e424075cd3f55e0255ac0bdce3c6f192e424092393bbee2255ac0ff8fb86c192e4240331af9bce2255ac0adb13a28172e4240e7e44526e0255ac06bf0be2a172e4240b144b126e0255ac0e27c4512182e4240ab6dd454e0255ac0e27c4512182e4240
  bbox:
  - -104.5919643
  - 36.3600817
  - -104.591806
  - 36.3601512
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
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000026 — Immanuel Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; exterior photos in Text PDF viewed (Photos PDF not digitized). 1938 small one-story Late Gothic Revival stucco frame church, east front-facing steep gable with ribbed-steel (white in photos) roof, square entrance/bell tower at southeast corner with Gothic stepped parapet and wood louvers, pointed-arch windows on east front and three-bay north/south sides, stoop over entrance, blue/yellow stained glass.

Nomination availability: Text PDF digitized with embedded exterior photos viewed; Photos PDF not yet digitized (placeholder).

## Match decision

Score 115, point-in-footprint, Overture name exact 'Immanuel Lutheran Church', 107.0 m2; outline notch at southeast is the tower protrusion. Parsonage/mobile home north excluded. Accepted.
Chosen primary GERS `95b37f71-edd6-470f-a0c7-545f33c7817f` v3, area 107.0 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.59186245, 36.36011417), never the NRHP point (-104.59187999999995, 36.360123000000044).

Identity concerns: strong (name exact, point-in-footprint).

Footprint problem: tower merged into outline as southeast notch; modelled as explicit tower mass.

## Model / stages / palette / heights

Frame: u east at 0.1deg (nave u[-9.1,4.1], tower east to u=5.6 at south v[-3.6,-0.4]), v north across 7.7 m.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.6 m / total 7.6 m. Eave 3.6 m, nave ridge 6.0 m, total 7.6 m at tower parapet, from photos/form; Overture height 2.78 m rejected as ML underestimate.
Gaps/inference: stained-glass colour not modelled; stepped parapet simplified to blocks.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: detached floating cross removed, cross attached on tower; crenellated cap replaced by three-step Gothic parapet; louvered belfry openings with slats; east-front pointed pair and taller three-bay stained-glass (blue accent) side windows; white stucco / pale ribbed-steel roof. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 15000026 Immanuel Lutheran Church

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/15000026-sheet.jpg, 15000026-render.png) and compared with nomination Section 7 text (cache-nm6/15000026-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/15000026-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2.5/2/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Detached floating cross beside church and crenellated tower cap instead of Gothic stepped parapet with wood louvers; east front pointed windows/entry not readable.
footprintProblem: none

## Evidence critique
Identity exact-name/point-in-footprint. Only ~2 side windows vs three-bay sides, stained glass absent, stucco beige. Remove/reattach cross.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Floating cross gone, cross on tower; three-step Gothic parapet, louvered belfry, pointed east pair and three-bay blue stained-glass sides match photos; stucco pale, roof pale ribbed. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Stucco/roof still slightly beige-grey; stained glass flat blue.
footprintProblem: none
