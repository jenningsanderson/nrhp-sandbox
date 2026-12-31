---
nrhp_ref: '87000882'
name: Colfax County Courthouse
state: new-mexico
county: colfax
city: Raton
address: Third and Savage
gers_id: 5939ad1a-9bc2-4f6b-a011-7096e421588a
overture_version: 2
status: finished
held_reason: null
lon: -104.44102745
lat: 36.90414017
eave_height_m: 13.0
total_height_m: 16.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000882
sculpt: sculpt.py
anchor:
  lon: -104.44102745
  lat: 36.90414017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000a83d80a0371c5ac0f8aa9509bf734240a118b4eb391c5ac0e55311b8bf734240b383a5153a1c5ac00ad40737be734240a7d5eb713a1c5ac0a5c6df51be734240a1fe0ea03a1c5ac0abd106bbbc73424005c47f153b1c5ac082806bddbc734240299a62693b1c5ac09525df11ba734240a6bb46263b1c5ac036ef93feb9734240591eff603b1c5ac0dd674b0cb87342407d0e87003b1c5ac019f6c5efb77342408e79782a3b1c5ac01a2a1087b67342403c6de8c1381c5ac05c0531d0b5734240fb7d5aa0381c5ac0e42abb05b773424096b8e92a381c5ac0a23b2de4b6734240c6562b6e371c5ac0048d9944bd7342408a24d5d2371c5ac05ebef561bd734240a83d80a0371c5ac0f8aa9509bf734240
  bbox:
  - -104.4411262
  - 36.903986
  - -104.4408832
  - 36.9042883
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 87000882 — Colfax County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (southeast corner view). 1936 Art Deco five-story blond brick courthouse, rectangular plan on sloping site, truncated hipped tile roof at top with flat lower roofs, steps symmetrically down north/south, faces east, geometric bas-relief cornice, rounded glazed-tile corners, one chimney at southwest corner, metal casement centre-pivot windows, two-story arch entry with farmer/miner/cattle reliefs, four aluminium/glass doors, brand panels and transoms.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 115, Overture name exact 'Colfax County Courthouse', 545.3 m2, stepped outline. Accepted.
Chosen primary GERS `5939ad1a-9bc2-4f6b-a011-7096e421588a` v2, area 545.3 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.44102745, 36.90414017), never the NRHP point (-104.44099639599995, 36.90424021900003).

Identity concerns: strong (name exact).

Footprint problem: stepped outline from slope/terraces; modelled as main block + east front block + truncated hip top.

## Model / stages / palette / heights

Frame: u NNE at 79.5deg along east facade, v WNW; east front at v=-11.1, main block u[-15.7,16.0] v[-8.7,4.7].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 13.0 m / total 16.5 m. Eave 13.0 m/total 16.5 m from five-story form and photo; Overture height 10.43 m seems low for five stories on slope and is flagged, not used as total.
Gaps/inference: bas-relief/brand panels simplified to bands/slabs; rounded corners not modelled.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: blond brick; flat lower roofs behind parapets and truncated tile roof as steep mansard frustum with flat top; five-story regular fenestration on east and all side elevations (no blank walls); two-story entry arch with relief piers/panels; dentilled bas-relief cornice; rounded corners. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Truncated tile roof steepened (1.9 m inset, top 16.9 m) with tile coursing bands on the slope; bas-relief dentils enlarged and carried around all cornices, geometric relief panels above east windows, rounded corners in pale glazed tile. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 87000882 Colfax County Courthouse

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/87000882-sheet.jpg, 87000882-render.png) and compared with nomination Section 7 text (cache-nm6/87000882-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/87000882-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2/2/3/3.5 = 2.70
Verdict: HELD
Largest discrepancy: Five-story Art Deco facade/entry arch with reliefs absent; windows clustered on one face, side elevations nearly blank for five stories.
footprintProblem: none

## Evidence critique
Identity exact-name. Truncated hip tile roof messy/stepped, rounded glazed-tile corners and bas-relief cornice not modelled, blond brick beige acceptable.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Five-story regular fenestration on all elevations, two-story entry arch, blond brick and truncated tile roof; roof reads flat red slabs, bas-relief cornice/reliefs and rounded glazed corners weak. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Art Deco relief/cornice and truncated tile roof still slab-like.
footprintProblem: none

## Re-judge (stage 6)
Steepened truncated tile roof with coursing, dentils around cornices, relief panels, pale glazed rounded corners, five-story regular fenestration, entry arch and blond brick. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Truncated tile roof still slab-like and Art Deco relief remains shallow.
footprintProblem: none
