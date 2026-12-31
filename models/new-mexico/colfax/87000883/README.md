---
nrhp_ref: '87000883'
name: Colfax County Courthouse in Springer
state: new-mexico
county: colfax
city: Springer
address: 614 Maxwell Ave.
gers_id: 8b7de2b6-07e3-4dd9-9047-f2c2d50546db
overture_version: 3
status: finished
held_reason: null
lon: -104.59524117
lat: 36.36392845
eave_height_m: 7.0
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000883
sculpt: sculpt.py
anchor:
  lon: -104.59524117
  lat: 36.36392845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007e0860b914265ac07fc6e0bc932e4240de27a2ba14265ac0a1aaf875962e4240c524b78116265ac0772b4b74962e42408f84228216265ac041b62c5f972e4240f2237ec51a265ac0eeb7d15b972e424028c412c51a265ac0ef192e17962e4240bc523b681b265ac05a5a5716962e4240f2f2cf671b265ac04f289f79942e4240fe4465c31a265ac0e4e7757a942e424034e5f9c21a265ac008967e1d932e4240b3d0ce6916265ac05b94d920932e42407d303a6a16265ac0554733bb932e42407e0860b914265ac07fc6e0bc932e4240
  bbox:
  - -104.5954228
  - 36.3638646
  - -104.5950149
  - 36.3639945
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 87000883 — Colfax County Courthouse in Springer

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (northwest corner view showing east tower front and long north side). 1882 Second Empire two-story linear church-form courthouse, three-story central tower/pavilion on symmetrical east front, mansard and hipped shingled roofs, bracketed cornice, painted brick, square central pavilion windows on three sides, paired 2/2 sash with six-light transoms and segmental/soldier arches, pitched roof behind, several chimneys, front gabled to meet tower, rear hipped with small gablet, stone foundation, small rear brick jail extension with hipped roof; now museum/interpretive centre.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Matches file had ZERO candidates; NRHP point (-104.59127,36.49815) is far north of Springer and wrong. Reassigned from same-release Overture dump: 'Santa Fe Trail Interpretive Center' 443.2 m2 in Springer, outline main rectangle plus east central-pavilion protrusion about 9 m wide centred on east facade, matching nomination plan and museum use. 'Historic Colfax County Courthouse' in Cimarron is a different building and was not used.
Chosen primary GERS `8b7de2b6-07e3-4dd9-9047-f2c2d50546db` v3, area 443.2 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.59524117, 36.36392845), never the NRHP point (-104.59126690499994, 36.49814831500004).

Identity concerns: strong by outline pavilion, Springer location and museum use, but matches-empty/wrong point flagged for coordinator.

Footprint problem: pavilion protrusion is wider than tower; modelled as front wings + narrower tower. Rear jail merged as west protrusion.

## Model / stages / palette / heights

Frame: u east at 0.1deg (main block u[-12.8,11.0], east pavilion to u=20.3, rear jail west to u=-16.3), v north across 14.3 m.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 7.0 m / total 14.5 m. Eave 7.0 m, main ridge 9.5 m, total 14.5 m at tower spire from two/three-story form and photo; Overture height 5.25 m rejected as ML underestimate.
Gaps/inference: mansard tower cap approximated by inset box + pyramid spire; bracketed cornice as band.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: squat pyramid replaced by tower mansard cap + tall narrow spire at photo scale (total raised); main gable replaced by Second Empire mansard with dormers and hipped roof behind; bracketed cornice with brackets; paired sash windows; painted brick. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Tower narrowed (5.3 m) and raised (walls 12.2 m, cap 13.9 m, spire 17.7 m) so it no longer reads squat/merged with the pavilion; rear jail demoted lower and plainer; painted brick lightened (read beige). Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 87000883 Colfax County Courthouse in Springer

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/87000883-sheet.jpg, 87000883-render.png) and compared with nomination Section 7 text (cache-nm6/87000883-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/87000883-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2.5/2/2.5/3 = 2.60
Verdict: HELD
Largest discrepancy: Tall tower spire in photo replaced by squat pyramid cap; mansard/hipped Second Empire roofs and bracketed cornice lost.
footprintProblem: merged

## Evidence critique
Identity strong by Springer location, pavilion outline and museum use despite wrong NRHP point. Paired sash sparse, painted brick beige, rear jail merged.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Tower mansard cap plus tall spire restored, Second Empire mansard with dormers, bracketed cornice, paired sash; tower still squat vs photo proportions, painted brick beige, rear jail merged. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Tower proportions squat vs photo; rear jail merged into outline.
footprintProblem: merged

## Re-judge (stage 6)
Tower narrowed/raised with mansard cap and tall spire no longer squat, Second Empire mansard/dormers, bracketed cornice, paired sash, lightened painted brick, jail demoted. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Rear jail remains a plain merged/detached-looking box in outline.
footprintProblem: merged
