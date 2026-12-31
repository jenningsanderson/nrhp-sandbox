---
nrhp_ref: '100000630'
name: Dunbar, Paul Laurence, Elementary School
state: new-mexico
county: dona_ana
city: Vado
address: 325 Holguin Rd.
gers_id: 1afa326a-20a4-4322-b327-d1bcc54da206
overture_version: 4
status: finished
held_reason: null
lon: -106.66276955
lat: 32.11830134
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000630
sculpt: sculpt.py
anchor:
  lon: -106.66276955
  lat: 32.11830134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005e4c33dd6baa5ac074eb353d280f40406f8912e36baa5ac02ecfde74260f4040941d763a6baa5ac087d2286e260f4040b7ae3d586baa5ac0d38ed1f01c0f4040655af67f69aa5ac033970ae01c0f40407769c36169aa5ac04c169c66260f4040884446ac6aaa5ac06f905a72260f40404167d2a66aaa5ac0e5304e32280f40405e4c33dd6baa5ac074eb353d280f4040
  bbox:
  - -106.6628349
  - 32.1180687
  - -106.662682
  - 32.1184155
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000630 — Dunbar, Paul Laurence, Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; exterior/interior photos and floor plan in Text PDF viewed (Photos endpoint placeholder). 1926 rectangular red-brick school with mottled white bands, symmetrical east facade with centre entrance and a window each side, low-pitch hip asphalt roof, gabled vents north/south, north/south banks of four windows, rear centre entrance with bank of four each side, three chimneys, concrete steps/ramp, double steel doors with transom.

Nomination availability: Text PDF digitized with embedded photos/plan viewed; Photos PDF is a placeholder (not separately digitized).

## Match decision

Score 90 point-in-footprint, 375.3 m2; outline main N-S block plus north wing matches floor plan. Accepted.
Chosen primary GERS `1afa326a-20a4-4322-b327-d1bcc54da206` v4, area 375.3 m²,
sources ['Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.66276955, 32.11830134), never the NRHP point (-106.66272999999995, 32.11819500000007).

Identity concerns: strong (point-in-footprint, plan agreement).

Footprint problem: north wing merged into outline; modelled as separate hip-roofed mass.

## Model / stages / palette / heights

Frame: u northward at 88.8deg (main block u[-25.6,6.6]), v westward; east main facade at v=-8.1, rear west at v=2.5, north wing u[6.6,12.5] v[-0.7,6.3].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.6 m / total 4.8 m. Eave 3.6 m/total 4.8 m from one-story form and photo proportion; Overture height 3.41 m is below modelled ridge, flagged.
Gaps/inference: gabled roof vents simplified; mottled white brick bands indicated by trim band only.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: red brick with mottled white bands replacing beige; banks of four windows on north, south and rear (grouped, regular) replacing singletons; symmetrical east entrance; gabled vents; low hip roof and three chimneys kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 100000630 Dunbar, Paul Laurence, Elementary School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/100000630-sheet.jpg, 100000630-render.png) and compared with nomination Section 7 text (cache-nm6/100000630-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/100000630-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/2.5/2.5/2/4 = 2.90
Verdict: HELD
Largest discrepancy: Red brick with mottled white bands rendered beige; banks of four windows north/south/rear reduced to 2-3 singletons.
footprintProblem: merged

## Evidence critique
Identity point-in-footprint, hip roof and north wing plan good. Symmetrical east entrance, gabled vents and three chimneys token.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 4: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Red brick with pale bands, banks of four windows north/south/rear, symmetrical east entrance, gabled vents, hip roof and chimneys; roof dark/large, entrance detail token. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Entrance/vents/chimneys token; dark oversized hip roof.
footprintProblem: merged
