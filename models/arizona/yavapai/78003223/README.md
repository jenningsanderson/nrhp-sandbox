---
nrhp_ref: '78003223'
name: Detwiler House
state: arizona
county: yavapai
city: Prescott
address: 310 N. Alarcon
gers_id: 232e3145-2c9c-40ed-baef-4f3f95b6ce75
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.466061
lat: 34.5456575
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003223
sculpt: sculpt.py
anchor:
  lon: -112.466061
  lat: 34.5456575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d690b8c7d21d5cc00f27309dd6454140d690b8c7d21d5cc0202a8d98d94541409fe74f1bd51d5cc0202a8d98d94541409fe74f1bd51d5cc00f27309dd6454140d690b8c7d21d5cc00f27309dd6454140
  bbox:
  - -112.466132
  - 34.545612
  - -112.46599
  - 34.545703
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003223 — Detwiler House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: assumptive nearest, small margin, awaiting re-judge. No judge scores claimed.

## Evidence

c.1900 Detwiler frame cottage ~30x45ft, horizontal siding below eaves, shingles above, truncated-hip roof with single off-center front gable over bay window full gable width, fan window in gable, jigsaw brackets under gable, irregular plan deeper than wide. Inventory text + front photo viewed.

## Match decision

Chosen GERS `232e3145-2c9c-40ed-baef-4f3f95b6ce75` v2, score 25.9, dist 14.1 m,
area 131.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 131m2 at 14.1m matches 30x45ft (125m2) and latitude ordering; margin small over neighbours, identity_held assumptive.
Anchor = footprint ring vertex-mean (-112.46606100, 34.54565750), never the NRHP point [-112.46583573299995, 34.54560896500004].

## Model / stages / palette / heights

1. Massing: modelled 9.1×13.7 m block on footprint axes (u at 180°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.78, 0.72, 0.6, 1], roof [0.42, 0.36, 0.3, 1], accent [0.22, 0.24, 0.2, 1], texture siding — from evidence, not generic tan.

Heights eave 4.2 m / total 7.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): off-center front gable and full-width bay pushed proud of the front wall, bay window and enlarged fan window on the bay/gable wall, jigsaw brackets and gable trim board, regular side/rear rhythm.

## Judge reviews

# Judge — 78003223 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: off-center front gable over full-width bay window with fan window/jigsaw brackets is on far side and not legible
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Truncated-hip cottage deeper than wide, siding/shingle palette and footprint matching 30x45ft are correct. Openings sparse; signature front gable/bay/fan window must read from front for pass.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: off-center front gable/full-width bay/fan window geometry overlaps messily in render; shingle band reads as triangular eave regression
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Bay pushed proud, fan window/brackets/trim and regular side rhythm improve stage-3 legibility, but bay-window overlap is complexity without clean evidence — detail regression flagged. Footprint size fit good.
