---
nrhp_ref: '15000262'
name: Chope's Town Cafe and Bar
state: new-mexico
county: dona_ana
city: La Mesa
address: 16145 NM 28
gers_id: 5e86ef7d-86f4-4247-9ea6-1e3a28565760
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.706057
lat: 32.11912985
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000262
sculpt: sculpt.py
anchor:
  lon: -106.706057
  lat: 32.11912985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ad927eb12dad5ac003b2d7bb3f0f404095ee53fa2ead5ac06138d730430f4040a57be76132ad5ac03308628f3f0f4040bd1f121931ad5ac0d581621a3c0f4040ad927eb12dad5ac003b2d7bb3f0f4040
  bbox:
  - -106.7062001
  - 32.1190217
  - -106.7059139
  - 32.119238
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000262 — Chope's Town Cafe and Bar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; aerial, floor plans and photos in Text PDF viewed (Photos PDF not digitized). Cafe begun 1915 in a c.1880 house, one-story adobe stucco, side-gable asphalt roof, rear additions, entrance moved to north side, sash replaced by fixed/sliding metal windows; bar 1949 plain rectangular flat-roof adobe stucco building northwest of cafe with east entrance; casita 1957 flat-roof concrete block behind bar; two 1950s back-lit plastic signs.

Nomination availability: Text PDF digitized with embedded aerial/plans/photos viewed; Photos PDF not yet digitized (placeholder).

## Match decision

Matches file had ZERO candidates and NRHP point (-106.4222,32.0795) is far east of La Mesa. Reassigned from same-release Overture dump by name at the NM 28 site: cafe 'Chope's' 319.0 m2 and bar 'Chope's Bar' 186.0 m2 northwest, both modelled as FOOTPRINTS. Casita behind bar not separately identified in dump.
Chosen primary GERS `5e86ef7d-86f4-4247-9ea6-1e3a28565760` v2, area 319.0 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.70605700, 32.11912985), never the NRHP point (-106.42219999999998, 32.07950000000005).

Additional footprints modelled (same nomination):
- `456469f5-e7cd-4800-b0a6-eb7ee7ae3c0b` v2, area 186.0 m², Overture name "Chope's Bar"

Identity concerns: strong by Overture names and aerial/plan agreement; matches-empty/wrong point flagged for coordinator.

Footprint problem: cafe and bar are separate footprints about 45 m apart with parking/casita between; casita not modelled (not identified). Bar outline simplified to rectangle in cafe frame.

## Model / stages / palette / heights

Frame: u NE at 32deg along cafe (cafe u[-11.6,11.6] v[-6.9,6.9], highway/east side u+), v NW; bar centred near (4.8,45.3) in this frame.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.4 m / total 4.8 m. Cafe eave 3.4 m/total 4.8 m, bar 3.6 m flat, from one-story form/photos; Overture heights 2.27/2.78 m rejected as ML underestimates.
Gaps/inference: sign lettering not modelled (slabs only); casita omitted; rear cafe additions merged in rectangle.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: contributing casita added behind bar (shed roof, door/windows); bar flat roof behind parapet; two back-lit signs rebuilt as pole signs with panels at proper scale instead of red roof slabs; adobe stucco cafe side-gable kept. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

All glazing changed from red accent to pale trim (red reserved for the two pole signs), openings densified on cafe/bar/casita including bar south/west; matching entrance canopies and parapet coping tie the split masses together. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 15000262 Chope's Town Cafe and Bar

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/15000262-sheet.jpg, 15000262-render.png) and compared with nomination Section 7 text (cache-nm6/15000262-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/15000262-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2/2/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: Casita (contributing) omitted; bar flat roof rendered gabled, back-lit signs as red roof slabs, openings sparse red singletons.
footprintProblem: split

## Evidence critique
Identity strong by Overture names 'Chope's'/'Chope's Bar' despite wrong NRHP point. Cafe side-gable adobe mass acceptable; rear additions merged.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Contributing casita added, bar flat parapeted roof, pole signs replace red roof slabs, adobe cafe gable kept; signs thin/red, openings sparse red singletons, split masses far apart. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Sparse red openings; split cafe/bar/casita relationship weak.
footprintProblem: split

## Re-judge (stage 6)
Glazing now pale trim with red reserved for pole signs, openings densified on cafe/bar/casita, matching canopies/coping tie masses; signs still thin. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Split cafe/bar/casita relationship weak; masses far apart.
footprintProblem: split
