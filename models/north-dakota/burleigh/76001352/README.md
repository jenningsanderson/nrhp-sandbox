---
nrhp_ref: '76001352'
name: Patterson Hotel
state: north-dakota
county: Burleigh
city: Bismarck
address: 422 E. Main Ave.
gers_id: 46cac45a-e736-4cbc-a878-9001ce22527d
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Shared merged-block
  portion remains far too squat/wide for 7-10 storey hotel despite pilasters/cornice/name panels.
lon: -100.7852729
lat: 46.8058935
eave_height_m: 24.0
total_height_m: 34.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001352
quality:
  verdict: HELD
  score: 2.4
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Shared merged-block
    portion remains far too squat/wide for 7-10 storey hotel despite pilasters/cornice/name panels.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3
  - 1.5
sculpt: sculpt.py
anchor:
  lon: -100.7852729
  lat: 46.8058935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000041dfcc9e3a3259c0d4f02dac1b674740891b01263a3259c0552bb8c436674740dee3f159433259c0d204e51137674740bac55796433259c05c470b8629674740a598cd2d3e3259c0f7ddbe5829674740c8128c393e3259c01cee23b726674740aaf644323f3259c0ec6987bf2667474098b9652c3f3259c0e0fd4c1828674740a33039ff403259c05776662728674740f72e9402413259c0d40d14782767474085a4051e4e3259c0695721e527674740fc4a31514e3259c033dfc14f1c674740319a95ed433259c051ca5af91b67474041dfcc9e3a3259c0d4f02dac1b674740
  bbox:
  - -100.7860301
  - 46.805532
  - -100.7847991
  - 46.8063681
publishable: false
---

# 76001352 — Patterson Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Patterson Hotel: originally 7 stories, 75ft Main (south) x 150ft Fifth (east), steel-reinforced concrete, custom brick upper, cream Bedford stone ground, curved SE corner diagonal entrance with granite Doric columns/entablature, stone name panels between 5th/6th, massive modillion cornice, 8th/9th/partial 10th floors + elevator towers added. Photo viewed (Main+Fifth as built). Shared merged block footprint with E.G. Patterson + Soo; SE portion modelled.

Chosen GERS `46cac45a-e736-4cbc-a878-9001ce22527d` v3, score 90.0, dist 0.0m,
area 5705.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: shared merged GERS block; portion modelled, held.
Status: held pending judge. Held: shared merged block footprint (5705m2) with 82001310/83001927; SE portion modelled, identity held.
Anchor = footprint ring vertex-mean (-100.7852729, 46.8058935), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 24.0m, total 34.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): merged-block silhouette strengthened: full-height bay pilasters both fronts, massive modillion cornice, stone name panels and curved-corner entrance drum/entablature; shared-block identity trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
