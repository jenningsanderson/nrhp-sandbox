---
nrhp_ref: 00000812
name: Toltec Lodge
state: arizona
county: yavapai
city: Prescott
address: 228 High St.
gers_id: 45c0bcf7-0cf2-4485-b71e-ae9865e56775
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.48013054
lat: 34.53964039
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000812
sculpt: sculpt.py
anchor:
  lon: -112.48013054
  lat: 34.53964039
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000030ed4042b91e5cc0deb7109a134541407ea19119b91e5cc02aedc33016454140b83d4162bb1e5cc09bbc129216454140ff31be79bb1e5cc0aeff290b15454140ff00101cbc1e5cc049f2012615454140f30d3b42bc1e5cc0a9ec05b0124541405f68098dbb1e5cc0bbfbd29112454140e12f1cbebb1e5cc0b1cf52680f4541406600039cb91e5cc0523de30c0f45414000aebf80b91e5cc074df7bc9104541405ae2b7d7b81e5cc0b06df6ac104541405498adabb81e5cc06d44e6801345414030ed4042b91e5cc0deb7109a13454140
  bbox:
  - -112.4802404
  - 34.5395218
  - -112.4800214
  - 34.5397513
publishable: false
footprint_problem: too-big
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000812 — Toltec Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: nearest rejected on size; second candidate chosen, awaiting re-judge. No judge scores claimed.

## Evidence

One-story brick Craftsman/Prairie bungalow 33x74ft, broad side front, cross-gabled moderate-pitch wood-shingle roof, deep eaves, partial-width front porch 20x12ft under open-timbered front gable on square brick pillars, grouped casements flanking fixed panes, oak front door, exterior brick chimney. Photos 1-2 viewed.

## Match decision

Chosen GERS `45c0bcf7-0cf2-4485-b71e-ae9865e56775` v2, score 26.8, dist 13.2 m,
area 365.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Rejected nearest 88.5m2 (too small for 2754sqft house, likely ancillary); chose 365.8m2 candidate 13.2m, size/orientation convergence with 33x74ft plan plus porch. identity_held assumptive.
Anchor = footprint ring vertex-mean (-112.48013054, 34.53964039), never the NRHP point [-112.48036692699998, 34.539746756000056].

## Model / stages / palette / heights

1. Massing: modelled 22.6×10.1 m block on footprint axes (u at 180°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.5, 0.26, 0.2, 1], roof [0.38, 0.3, 0.24, 1], accent [0.18, 0.2, 0.18, 1], texture brick — from evidence, not generic tan.

Heights eave 3.4 m / total 5.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): thin porch columns replaced with square brick pillars under an open-timbered gable (beam, king post, diagonal braces); main/cross-gable roof overshoot trimmed; grouped casements widened; exterior brick chimney moved proud of the end wall. Oversize footprint identity still held.

## Judge reviews

# Judge — 00000812 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: porch on thin classical columns instead of square brick pillars under open-timbered gable; roof planes overshoot
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Brick palette and low cross-gabled bungalow mass are right in spirit, but intersecting gables are over-complicated with projecting eave points, grouped casements are sparse, and 365.8m2 footprint exceeds 33x74ft plan plus porch. Exterior chimney not legible in render.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: oversize 365.8m2 footprint for 33x74ft house; cross-gable eave points still overshoot walls
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Square brick porch pillars, open-timbered gable and proud chimney are clear stage-5 gains over stage-3 thin columns; grouped casements regular. No complexity-without-evidence regression.
