---
nrhp_ref: '88001549'
name: University President's House
state: new-mexico
county: dona_ana
city: Las Cruces
address: S of University Ave. between Espina and Solano, NMSU
gers_id: 56b6a7d5-b1fb-4737-8d15-4df1fa62a4c4
overture_version: 2
status: finished
held_reason: null
lon: -106.75502286
lat: 32.28396127
eave_height_m: 6.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001549.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001549.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001549
sculpt: sculpt.py
anchor:
  lon: -106.75502286
  lat: 32.28396127
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001e74644051b05ac0180225aa5c244040db78663854b05ac054200e6d5b244040edfdfcad53b05ac038ff65ad57244040db08d51753b05ac03e6079eb5724404035c703db52b05ac08c310b48562440408fa2732351b05ac04b56eafe5624404053420b6451b05ac0ea758bc05824404018b72cba50b05ac0c1520207592440401e74644051b05ac0180225aa5c244040
  bbox:
  - -106.7551404
  - 32.2838831
  - -106.7549272
  - 32.2840779
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001549 — University President's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1918 two-story square Prairie-style brick house, low hip asphalt roofs with large soffited overhang, arched 8/2 wood double-hung windows on ground floor, grouped single-lite casements with continuous sill/lintel on second floor, small rear addition; now Nason House.

Nomination availability: Text PDF digitized and read; Photos PDF not yet digitized (placeholder) — text-only evidence.

## Match decision

Score 39.2, dist 0.8 m, 279.8 m2, Overture name 'Nason House' (renamed, same building). Accepted.
Chosen primary GERS `56b6a7d5-b1fb-4737-8d15-4df1fa62a4c4` v2, area 279.8 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.75502286, 32.28396127), never the NRHP point (-106.75507082799999, 32.28406326000004).

Identity concerns: strong by renamed name/distance; facade direction inferred.

Footprint problem: rear addition merged into outline; modelled as lower flat mass.

## Model / stages / palette / heights

Frame: u ENE at 13.8deg, v NNW; main square block u[-8.7,8.9] v[-1.9,11.1], rear addition south v[-7.6,-1.5]; entry placed on south facade (reading flagged, photos not digitized).

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 6.6 m / total 8.4 m. Eave 6.6 m/total 8.4 m from two-story Prairie form; Overture height 5.71 m flagged as low.
Gaps/inference: soffit detail simplified to overhang; grouped casements as wide windows.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: Prairie brick house in red-brown brick replacing beige stucco; grouped second-floor casements (3 per bay) with continuous sill/lintel bands; arched ground-floor windows kept; rear addition lowered, hip-roofed and fenestrated; low hip overhang kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 88001549 University President's House

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/88001549-sheet.jpg, 88001549-render.png) and compared with nomination Section 7 text (cache-nm6/88001549-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/88001549-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/3/3/2.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Prairie brick house rendered beige stucco; grouped second-floor casements with continuous sill/lintel token, rear addition oversized blank mass.
footprintProblem: merged

## Evidence critique
Low hip roof with overhang and arched ground windows read; identity strong by 'Nason House'/distance, facade inferred, text-only.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Red-brown Prairie brick, grouped second-floor casements with continuous sill/lintel bands, arched ground windows, rear addition lowered/hip-roofed/fenestrated, low hip overhang; roof dark/large, facade text-only. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Dark oversized roof; rear addition merged.
footprintProblem: merged
