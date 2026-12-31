---
nrhp_ref: '96000259'
name: Kearny School
state: new-mexico
county: colfax
city: Raton
address: 800 S. 3rd St.
gers_id: e35c4201-7e8e-44c4-9a42-efe55a33de3d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.44289457
lat: 36.89503751
eave_height_m: 5.9
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000259
sculpt: sculpt.py
anchor:
  lon: -104.44289457
  lat: 36.89503751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002a000000335cd372561c5ac063aeb1f09a7242406e855561581c5ac0e0e302869b724240022b8716591c5ac03656629e9572424043e966da591c5ac07e4adfb595724240730e43505a1c5ac0f7d4a01e917242404ebc5ef55b1c5ac021de848c91724240bf15e4c25c1c5ac0a48e8eab9172424048e2e5e95c1c5ac0e655421c90724240d63d0d735d1c5ac02d4abf339072424053bb15785d1c5ac0c8844ebe8f724240061eceb25d1c5ac0c8844ebe8f7242405f4f2ad05d1c5ac046eee9ea8e724240874f3a91601c5ac045d4449f8f7242400a5c68f8601c5ac0bf5e06088b724240caee13515d1c5ac0e99b340d8a7242407d0cb1555d1c5ac0d70231bf8972424048e2e5e95c1c5ac0900eb4a78972424095c448e55c1c5ac072231bfe89724240b381cf6a5c1c5ac066eb2aee897242403604c7655c1c5ac03caefce88a72424038a0a52b581c5ac013bfbdc68972424032569bff571c5ac0bf5e06088b7242407baf100c561c5ac02a15f99a8a724240ce9662fd551c5ac0dc2ffa658b72424016f0d709541c5ac0776a89f08a7242408e23d6e2531c5ac0ed94b31c8d724240c997ab7a541c5ac088b59d5b8d724240bd039722541c5ac0f28d322c907242403a3c84f1531c5ac0f28d322c907242408e23d6e2531c5ac0b0e02307917242403af768bb531c5ac0742497ff90724240dbc01da8531c5ac0cd97721992724240b7b98cf6531c5ac00954ff2092724240e10a28d4531c5ac05b66c7fc92724240e7543200541c5ac097225404937242405e4315a3531c5ac090e3e20396724240f93889f7521c5ac001fbe8d495724240c453d9c1521c5ac07725130198724240d5e6a49c541c5ac023df008e9872424028cef68d541c5ac02ffd4b52997242405df28986561c5ac0cf7e49cf99724240335cd372561c5ac063aeb1f09a724240
  bbox:
  - -104.4434186
  - 36.8948259
  - -104.4425511
  - 36.8953712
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

# 96000259 — Kearny School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (east facade, entry detail, rear additions). 1936 PWA one-story Art Deco school, variegated brown brick, crenelated parapet with bevelled cast stone, symmetrical stepped east facade, central recessed double door in ogee arch with houndstooth brickwork, small porch/steps, alternating window bays and piers, recessed panels and chevron brickwork, 1/1 aluminium windows with concrete sills, rear classrooms and 1950 southwest wing/auditorium-gym.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 105, Overture name 'Kearney' (spelling variant), 2,475.7 m2 merged outline of school plus additions/gym wing. Accepted with merged-outline flag.
Chosen primary GERS `e35c4201-7e8e-44c4-9a42-efe55a33de3d` v2, area 2475.7 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.44289457, 36.89503751), never the NRHP point (-104.44274734199996, 36.89500857200005).

Identity concerns: strong (score, name variant).

Footprint problem: merged historic block + rear classrooms + 1950 wing/gym in 41-point outline; modelled as east front block + central gym + rear masses.

## Model / stages / palette / heights

Frame: u NNE at 80.5deg along east facade, v WNW; east front at v=-26.4, rear/additions west to v=43.3.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.2 m / total 6.2 m. Eave 5.2 m/total 6.2 m at parapet/gym from one-story form and photos; Overture height 4.44 m flagged as low.
Gaps/inference: ogee arch/houndstooth/chevron brickwork simplified; crenellation as blocks.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: pyramidal-hip masses replaced by flat roofs behind parapets; stepped central east bay in three tiers with ogee (pointed) entry, houndstooth row and chevron panels; grouped window bays between piers; crenelated parapet; variegated brown brick. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Historic east block raised to 5.9 m with taller grouped bays, enlarged houndstooth/chevron and crenellations; rear/gym/1950 masses demoted to 3.7-4.3 m, plainer parapets, smaller/fewer windows. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 96000259 Kearny School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/96000259-sheet.jpg, 96000259-render.png) and compared with nomination Section 7 text (cache-nm6/96000259-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/96000259-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: Flat-roof Art Deco school rendered as pyramidal-hip masses; stepped east facade with ogee-arch entry, houndstooth/chevron brickwork and crenelated parapet not readable.
footprintProblem: merged

## Evidence critique
Variegated brown brick beige, window bays sparse. Merged outline includes rear classrooms and 1950 gym wing dominating historic block.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Flat roofs behind parapets, stepped central east bay with ogee entry and grouped bays, variegated brown brick; historic facade tiny against merged rear/gym masses, houndstooth/chevron barely readable. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged additions dominate; Art Deco facade detail diluted.
footprintProblem: merged

## Re-judge (stage 6)
Historic east block raised with taller grouped bays, houndstooth/chevron/crenellations enlarged and additions demoted, but flat merged additions still overwhelm facade in all azimuths. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged rear/gym masses dominate; historic Art Deco facade is a thin strip at footprint scale.
footprintProblem: merged
