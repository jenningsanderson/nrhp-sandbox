---
nrhp_ref: 04000719
name: Mayer Red Brick Schoolhouse
state: arizona
county: yavapai
city: Mayer
address: Main St.
gers_id: 3ecd1fe2-04b5-4986-92ad-7feb867b9da2
overture_version: 2
status: finished
held_reason: null
lon: -112.2408486
lat: 34.3999876
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000719
sculpt: sculpt.py
anchor:
  lon: -112.2408486
  lat: 34.3999876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e102756f6a0f5cc0f63c24213633414022a7afe76b0f5cc0ab274e4931334140e82109b1690f5cc0419138752f334140a77dce38680f5cc08ca60e4d34334140e102756f6a0f5cc0f63c242136334140
  bbox:
  - -112.240961
  - 34.3998858
  - -112.2407362
  - 34.4000894
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000719 — Mayer Red Brick Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1914 red-brick school, hipped composition-shingle roof, concrete foundation/daylight basement, arched central front entry up broad steps, tall regular windows, north roof dormer with three arched attic openings, two brick chimneys (one capped below roof, one surviving), rear fire escape/additions. Photos front+back viewed.

## Match decision

Chosen GERS `3ecd1fe2-04b5-4986-92ad-7feb867b9da2` v2, score 90.0, dist 0.0 m,
area 253.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 90 point-in-footprint 253.6m2, clear margin; footprint rotated ~63deg, modelled on footprint axes.
Anchor = footprint ring vertex-mean (-112.24084860, 34.39998760), never the NRHP point [-112.24074391199997, 34.40002920500007].

## Model / stages / palette / heights

1. Massing: modelled 14×18 m block on footprint axes (u at 63°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.52, 0.24, 0.18, 1], roof [0.32, 0.3, 0.3, 1], accent [0.18, 0.2, 0.22, 1], texture brick — from evidence, not generic tan.

Heights eave 7.0 m / total 9.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 04000719 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 4/3.5/3.5/4/4.5 = 3.90
Verdict: PASS
Largest discrepancy: front arched entry/broad steps and north dormer triple-arch are under-modelled; rear annex box is crude
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Hipped red-brick school mass, regular tall windows, dormer and chimneys match front/back photos; score-90 point-in-footprint match. Roof eaves slightly heavy. No regression: windows stay regular, no invented ornament.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
