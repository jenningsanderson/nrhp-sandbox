---
nrhp_ref: '70000400'
name: Mills House
state: new-mexico
county: colfax
city: Springer
address: 509 1st St.
gers_id: db5f1ad8-4979-41d5-8151-17696942f140
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.59225992
lat: 36.35729414
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000400
sculpt: sculpt.py
anchor:
  lon: -104.59225992
  lat: 36.35729414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000090fc1c7ae6255ac08ea4ee14bc2d4240fb3c4679e6255ac0edeea600bd2d42405ae322ade7255ac0166e5402bd2d4240c5234cace7255ac03425a314be2d42409a0b5c1eeb255ac0b1a2ab19be2d4240584ae020eb255ac0a177746db92d4240667d6f78e6255ac0fa7abe66b92d4240d2bd9877e6255ac041b1ba7aba2d4240fbe02131e6255ac041b1ba7aba2d424067214b30e6255ac08ea4ee14bc2d424090fc1c7ae6255ac08ea4ee14bc2d4240
  bbox:
  - -104.5924761
  - 36.3572205
  - -104.5921746
  - 36.3573639
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000400 — Mills House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (southwest exterior, interior). Three-story adobe house painted white, dark metal mansard roof (Overture roof_shape=mansard), faces south, two-story wooden porch enclosing three sides, green trim, four chimneys, paired windows with shutters, dormers to third story, double-door entrance with rose-glass transom, larger west wing.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 115, Overture name exact 'Mills House', 397.5 m2, mansard roof_shape agrees. Accepted.
Chosen primary GERS `db5f1ad8-4979-41d5-8151-17696942f140` v3, area 397.5 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.59225992, 36.35729414), never the NRHP point (-104.59221551999997, 36.357248981000055).

Identity concerns: strong (name exact, roof shape agreement).

Footprint problem: porches merged into outline extents; modelled as porch slabs/columns on three sides inside/against outline.

## Model / stages / palette / heights

Frame: u east at -0.2deg (main block u[-19.4,6.1]), v north; south facade v=-8.1, porches south/east/west.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 6.8 m / total 9.8 m. Eave 6.8 m/total 9.8 m from three-story mansard form and photo; Overture height 5.32 m rejected as ML underestimate.
Gaps/inference: mansard approximated by inset box + hip cap; rose glass and shutter detail simplified.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: flat black slab replaced by steep dark mansard frustum with flat top; white painted adobe; two-story porch now readable on south, east and west with upper columns/rails/roofs; dormers breaking the mansard slope; green shutters and eave trim. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Mansard rebuilt steep: 1.5 m run lower slope to 9.05 m plus shallow upper break, dormers on both slopes breaking the steep face; green porch fascias so the two-story porches read distinct from the outline; white adobe lightened. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 70000400 Mills House

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/70000400-sheet.jpg, 70000400-render.png) and compared with nomination Section 7 text (cache-nm6/70000400-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/70000400-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2.5/2/3 = 2.50
Verdict: HELD
Largest discrepancy: Dark mansard roof rendered as flat black slab; white painted adobe beige, two-story porch on three sides not readable on all sides.
footprintProblem: merged

## Evidence critique
Identity exact-name. Dormers/chimneys token, paired shuttered windows sparse, green trim only hints. Porches merged into outline.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
White adobe, green shutters/trim, two-story porches readable on multiple sides, dormers in slope; mansard still reads as shallow dark hip/slab from above rather than steep mansard. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Mansard roof too shallow/slab-like; porches merged into outline.
footprintProblem: merged

## Re-judge (stage 6)
Steeper lower mansard slope with dormers breaking it, green porch fascias/shutters, two-story porches and lightened white adobe now readable. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Mansard still reads as broad dark hip from above; porches merged into outline.
footprintProblem: merged
