---
nrhp_ref: '78003219'
name: Burmister/Timerhoff House
state: arizona
county: yavapai
city: Prescott
address: 116 S. Mt. Vernon
gers_id: e15724dd-0330-44c7-b0fe-9b41571038c8
overture_version: 1
status: held
held_reason: 'identity_held: reassigned by size/address ordering, awaiting judge'
lon: -112.4634975
lat: 34.5414195
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003219
sculpt: sculpt.py
anchor:
  lon: -112.4634975
  lat: 34.5414195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cd8fbfb4a81d5cc080d6fcf84b454140fd135caca81d5cc08a1c226e4e454140c093162eab1d5cc02b14e97e4e454140910f7a36ab1d5cc021cec3094c454140cd8fbfb4a81d5cc080d6fcf84b454140
  bbox:
  - -112.463575
  - 34.541381
  - -112.46342
  - 34.541458
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: reassigned by size/address ordering, awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003219 — Burmister/Timerhoff House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: reassigned by size/address ordering, awaiting judge. No judge scores claimed.

## Evidence

1899 Queen Anne/Neoclassical wood house ~30x50ft, asymmetrical, central hipped roof with secondary gables/dormers, full front porch with pediment over entry and classical columns, horizontal siding, tall windows, brick chimney. Inventory text + front photo viewed.

## Match decision

Chosen GERS `e15724dd-0330-44c7-b0fe-9b41571038c8` v1, score 28.0, dist 12.0 m,
area 116.4 m², sources ['OpenStreetMap']. Rejected nearest 196.2m2 north neighbour (Hawkins claim/size); chose 116.4m2 candidate whose 14.2x8.5m plan matches 30x50ft and latitude ordering vs 122 S Mt Vernon. identity_held reassigned.
Anchor = footprint ring vertex-mean (-112.46349750, 34.54141950), never the NRHP point [-112.46329227299998, 34.541480172000036].

## Model / stages / palette / heights

1. Massing: modelled 9.1×15.2 m block on footprint axes (u at 180°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.76, 0.72, 0.64, 1], roof [0.44, 0.4, 0.36, 1], accent [0.22, 0.24, 0.22, 1], texture siding — from evidence, not generic tan.

Heights eave 6.2 m / total 9.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 78003219 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: dormers/secondary gables small and chimney not legible; side bay rhythm sparse
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Central hipped roof, full front porch with pedimented entry and classical columns, tall windows and siding palette match photo; reassigned footprint plan matches 30x50ft. Openings regular, porch identity strong.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
