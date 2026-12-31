---
nrhp_ref: '15000039'
name: Mesilla Park Elementary School
state: new-mexico
county: dona_ana
city: Las Cruces
address: 304 Bell Ave.
gers_id: 1d78aaf9-420b-4ea2-a557-0ce956e5d3a5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.76958839
lat: 32.27500794
eave_height_m: 4.9
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000039
sculpt: sculpt.py
anchor:
  lon: -106.76958839
  lat: 32.27500794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000c83d02243fb15ac090204bd52c234040188e31c13ab15ac0bdace4be3023404068041bd73fb15ac0bb89100d412340401f01929f43b15ac0e6b809ad3d23404079d965ae42b15ac0dcba9ba73a234040ea0a11cb41b15ac08ed59c723b2340405c0eaac340b15ac0193be1253823404053c6641646b15ac0aad95e66332340406665a0d744b15ac08857a3682f234040e0c4eb553fb15ac0092417523423404093a0095e3eb15ac0e1b0d93631234040bb75a33440b15ac09ac294922f23404056f2b1bb40b15ac099ea6e43312340404fcde50643b15ac0d0effb372f234040f140ae1e41b15ac0863c821b29234040e6fa88a93eb15ac079e4b44c2b234040c83d02243fb15ac090204bd52c234040
  bbox:
  - -106.7699028
  - 32.274692
  - -106.7692111
  - 32.2754227
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000039 — Mesilla Park Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; site/floor plans and main-facade photos in Text PDF viewed (Photos PDF not digitized). 1907 Henry Trost one-story Spanish Mission Revival school, yellow/red brick, hip roof, decorative pediment over main (west) entrance, centre entrance flanked by banks of sash windows, 1916 hip-roofed north/south classroom additions with banks of five sash, 1934 end additions, auditorium additions east, 1963 cafeteria, T-plan with long axis along Linden St., exposed rafter ends.

Nomination availability: Text PDF digitized with embedded plans/photos viewed; Photos PDF not yet digitized (placeholder).

## Match decision

REASSIGNED from same-release Overture dump: matches candidates were all distant houses; chosen 2,219.8 m2 footprint centred about 86 m ENE of NRHP point is the sprawling one-story school complex (height 5.53 m) whose outline/plan agreement with the nomination site plan is decisive. Coordinator: matches file missed this footprint.
Chosen primary GERS `1d78aaf9-420b-4ea2-a557-0ce956e5d3a5` v2, area 2219.8 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.76958839, 32.27500794), never the NRHP point (-106.77039399999995, 32.27474200000006).

Identity concerns: strong by size/plan/isolation as school complex, but dump reassignment and facade-step reading flagged.

Footprint problem: merged 1907 block + 1916/1934 additions + auditorium + cafeteria in one irregular outline; modelled as four explicit masses, west facade stepped in outline.

## Model / stages / palette / heights

Frame: u NE at 28deg (west main facade on stepped u[-26.2,-17.3] side), v NW along long school axis; masses inside u[-26.2,27.1] v[-30.4,37.7].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 4.4 m / total 6.2 m. Eave 4.4 m/total 6.2 m at hip ridge; Overture height 5.53 m between eave and ridge, split from form/photos.
Gaps/inference: pediment simplified; rafter ends omitted; addition-by-addition roof breaks approximated.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: yellow/red brick replacing beige; hip roof lowered with wide overhang and rafter ends, additions parapeted flat; pedimented Spanish Mission west entrance bay with arched niche and columns; banks of five sash windows on classroom additions. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

1907 historic block raised (eave 4.9 m) and Mission entrance bay/pediment enlarged; additions demoted to 3.5-3.7 m, plainer parapets, smaller window banks. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 15000039 Mesilla Park Elementary School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/15000039-sheet.jpg, 15000039-render.png) and compared with nomination Section 7 text (cache-nm6/15000039-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/15000039-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2/2/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: Spanish Mission Revival pedimented west entrance and banks of five sash windows absent; yellow/red brick beige under oversized brown hip roofs.
footprintProblem: merged

## Evidence critique
Identity strong by school-complex plan/site plan (matches missed footprint). Merged 1916/1934/auditorium/cafeteria additions dominate, rafter ends omitted.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Yellow/red brick, lowered hip roof with rafter ends, pedimented Mission west entrance, banks of five sash; entrance tiny and merged additions as flat slabs dominate. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged additions dominate; Mission entrance diluted.
footprintProblem: merged

## Re-judge (stage 6)
1907 block raised, Mission entrance/pediment enlarged, yellow/red brick, hip roof/rafter ends and sash banks present; additions demoted but still dominant. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged additions as pale flat slabs dominate; Mission entrance still small.
footprintProblem: merged
