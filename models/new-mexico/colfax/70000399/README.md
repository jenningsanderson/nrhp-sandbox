---
nrhp_ref: '70000399'
name: Dorsey Mansion
state: new-mexico
county: colfax
city: Abbott
address: About 12 mi. NE of Abbott off U.S. 56.
gers_id: ccafb18b-ebc1-40bb-a3c8-13dac0d7d9a0
overture_version: 2
status: held
identity_held: true
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; PROVISIONAL identity unnamed ~185m from point; fallback unmatched
  if judge rejects
lon: -104.19369203
lat: 36.48678421
eave_height_m: 6.5
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000399
sculpt: sculpt.py
anchor:
  lon: -104.19369203
  lat: 36.48678421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d09dbbb8680c5ac09cfddc2b4e3e4240472dded9680c5ac0f73aa92f4b3e424003c46ee9620c5ac05d9088844a3e42403f0dce96620c5ac071581af8513e42400839efff630c5ac059445e20523e4240bb9ba73a640c5ac0a96917d34c3e4240977a713d650c5ac06ddb9cef4c3e42403d1b03fc640c5ac0706c87d0523e42401f89f260660c5ac05958cbf8523e4240494dbb98660c5ac02b5ca0ee4d3e4240d09dbbb8680c5ac09cfddc2b4e3e4240
  bbox:
  - -104.1938996
  - 36.4866491
  - -104.1935174
  - 36.4869071
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; PROVISIONAL identity unnamed ~185m from point; fallback unmatched
    if judge rejects
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000399 — Dorsey Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (tower/veranda, log wing roofs, interior). Two connected two-story elements over stone basements: L-shaped squared/chinked log portion with wood-shingle roof and tapering fieldstone fireplace chimney on west wall; hewn sandstone portion with composition roof, octagonal tower with sculptured portraits, eagle and two gargoyles above, veranda around tower at first-story level; 36 rooms, seven fireplaces.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

PROVISIONAL REASSIGNMENT: all matches candidates scored 0; chosen 577.3 m2 residential/house footprint about 185 m west of NRHP point, outline of two connected bars with notch matching log+stone elements. Rejected 3,433.9 m2 ML blob east and small sheds. No Overture name; identity by size, residential class, isolation and two-bar shape only.
Chosen primary GERS `ccafb18b-ebc1-40bb-a3c8-13dac0d7d9a0` v2, area 577.3 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.19369203, 36.48678421), never the NRHP point (-104.19164822099998, 36.48669079600006).

Identity concerns: PROVISIONAL: unnamed, score 0 candidates, 185 m from point. Judge/coordinator should verify identity before publishing; fallback is unmatched.

Footprint problem: outline merges log and stone elements with a notch; tower/veranda not distinct in outline and placed from photos at northeast stone wing.

## Model / stages / palette / heights

Frame: u east at -4deg, v north; log wing west/north, stone wing east u[1.6,14.9] v[-13.9,11.3], octagonal tower near (10,8).

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 6.5 m / total 13.0 m. Eave 6.5 m (two stories over basement), total 13.0 m at tower cap, from photos/form; Overture height 4.09 m rejected as ML underestimate. Inference flagged.
Gaps/inference: sculptured portraits/eagle/gargoyles simplified/omitted; log chinking not modelled; veranda simplified.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: IDENTITY STILL HELD/UNVERIFIED (identity_held kept, no identity claimed): log wings now dark squared-log (accent) with pale chinking courses and steeper shingle roofs, clearly distinct from hewn-sandstone (wall) wing/tower; tapering fieldstone chimney; portrait panel, gargoyle blocks and eagle finial at tower scale. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Model only, identity still unverified and not claimed: log/sandstone/shingle colours lightened (read very dark), portrait panels on three tower faces, gargoyles and eagle enlarged, veranda rail added; south windows/door moved onto existing walls (were floating across the notch). Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 70000399 Dorsey Mansion

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/70000399-sheet.jpg, 70000399-render.png) and compared with nomination Section 7 text (cache-nm6/70000399-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/70000399-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2/2.5/1.5/2 = 2.10
Verdict: HELD
Largest discrepancy: PROVISIONAL IDENTITY UNVERIFIED: unnamed footprint 188m west of NRHP point, all candidates score 0, 7 contributing buildings in record; log vs hewn-sandstone elements rendered identical beige with pyramidal roofs.
footprintProblem: offset

## Evidence critique
Tower/veranda present but sculptured portraits/eagle/gargoyles, log chinking, tapering fieldstone chimney and steep log-wing roofs absent/simplified. Do not publish identity without independent verification (aerial/photo match); fallback unmatched. Outline also merges log+stone.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 1.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
IDENTITY STILL UNVERIFIED/HELD per brief: model quality only - dark log wings with pale chinking now distinct from sandstone wing/tower, steep roofs, turret, tapering chimney; overall very dark, portraits/eagle/gargoyles token. Cannot pass on unverified identity. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/2.5/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Unverified identity (188m offset, 7 contributing buildings); do not publish as Dorsey Mansion.
footprintProblem: wrong-identity

## Re-judge (stage 6)
Model only: log/sandstone/shingle lightened, portrait panels/gargoyles/eagle enlarged, veranda rail, floating south openings fixed; masses still dark and turret small. Identity not endorsed. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unverified (188m offset, 7 contributing buildings); do-not-publish flag stands regardless of model score.
footprintProblem: wrong-identity
