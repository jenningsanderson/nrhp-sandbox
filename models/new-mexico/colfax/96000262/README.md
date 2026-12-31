---
nrhp_ref: '96000262'
name: Longfellow School
state: new-mexico
county: colfax
city: Raton
address: 700 E. 4th ST.
gers_id: cac235a4-894d-4aab-9afa-52e70299b22c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.43290907
lat: 36.89723535
eave_height_m: 5.7
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000262
sculpt: sculpt.py
anchor:
  lon: -104.43290907
  lat: 36.89723535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000008bfcfa21b61b5ac037a5619dcf724240737275b6b61b5ac0639813b4c97242409885764eb31b5ac010864bd8c8724240d4ff8359b21b5ac0ac87d459d2724240d55e44dbb11b5ac0d921a3a8d8724240f8ef0bf9b11b5ac079758e01d97242408dddf41db21b5ac0af2c2c13d9724240d55e44dbb11b5ac06c312e0bdc7242403a3e5a9cb11b5ac0a1e8cb1cdc724240b75f3e59b11b5ac05f97e13fdd7242407026a60bb11b5ac09fc2b6eadf7242402f96d86bb01b5ac0619225cee572424021ae9cbdb31b5ac0e95b8bbbe672424026231dd4b41b5ac08311a04bdd7242405be8ef4ab71b5ac0a06cca15de7242400d349f73b71b5ac0f4fa93f8dc724240fb3bdba3b71b5ac02ab2310add724240193be125b81b5ac0bbc678ded7724240e98596d0b81b5ac0df6e490ed8724240cbc80f4bb91b5ac011058e5fd3724240d7ec9282b81b5ac0cae2fe23d37242403c6de8c1b81b5ac0663d6b6dd07242408bfcfa21b61b5ac037a5619dcf724240
  bbox:
  - -104.4331844
  - 36.8967543
  - -104.4326429
  - 36.8976664
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000262 — Longfellow School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (south/east facade, entry with chimney, rear addition). 1939 WPA one-story Moderne school, near-twin of Columbian: smooth brown brick, flat roof, modified T-plan, gym behind centre, entry in middle of stepped facade facing E. 4th St., three classrooms north and five south (1960s south extension) marked by groups of five 1/1 windows, portal on two square concrete posts, curved office walls, square chimney north of gym, 1970s library rear southwest.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

REASSIGNED to Overture-named 'LongFellow Elementary School' 2,676.1 m2, education/school, 205.9 m from NRHP point (point offset/wrong). Merged additions in outline flagged.
Chosen primary GERS `cac235a4-894d-4aab-9afa-52e70299b22c` v2, area 2676.1 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.43290907, 36.89723535), never the NRHP point (-104.43497979399996, 36.89817199600003).

Identity concerns: strong by Overture name and school class despite point offset; reassignment flagged.

Footprint problem: merged historic block + 1960s south extension + 1970s library in outline; modelled as east block + gym mass.

## Model / stages / palette / heights

Frame: u ESE at -9.2deg, v NNE along long facade; east front at u=16.4, gym behind centre west u[-21.4,-2.0].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.0 m / total 6.8 m. Eave 5.0 m/total 6.8 m at gym/chimney; Overture height 6.24 m between eave and total.
Gaps/inference: curved office walls approximated; portal as slab on two posts.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: sloped slab replaced by flat roof behind parapet; eight groups of five classroom windows; stepped entry bay with portal on two posts at proper scale; curved office walls; smooth brown brick. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Historic block raised to 5.7 m; 1960s south extension split out and demoted to 3.9 m with smaller window banks; entry bay stepped up, square portal posts, chimney enlarged to full scale. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 96000262 Longfellow School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/96000262-sheet.jpg, 96000262-render.png) and compared with nomination Section 7 text (cache-nm6/96000262-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/96000262-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2/2/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: Groups of five classroom windows, stepped entry with portal on two posts and curved office walls absent; flat roof as sloped slab, brown brick beige.
footprintProblem: merged

## Evidence critique
Identity strong by Overture school name despite 206m point offset. Merged 1960s extension/1970s library; chimney token.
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
Flat parapeted roof, groups of five windows, stepped entry with two-post portal, curved office walls, brown brick; merged extension/library dominate, chimney token. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged additions dominate; facade detail diluted.
footprintProblem: merged

## Re-judge (stage 6)
Historic block raised, south extension split/demoted, entry stepped up with square portal posts and full-scale chimney; grouped windows/curved office walls present. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged extension/library masses dominate; facade detail diluted.
footprintProblem: merged
