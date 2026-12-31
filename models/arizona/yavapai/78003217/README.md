---
nrhp_ref: '78003217'
name: Blumberg House
state: arizona
county: yavapai
city: Prescott
address: 143 N. Mt. Vernon
gers_id: d8c6e51a-f253-4af7-9a10-5cbb1e0787b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.462826
lat: 34.542656
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003217
sculpt: sculpt.py
anchor:
  lon: -112.462826
  lat: 34.542656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002bdf3312a11d5cc0062d2460744541405cffaecf9c1d5cc0062d2460744541405cffaecf9c1d5cc064cdc820774541402bdf3312a11d5cc064cdc820774541402bdf3312a11d5cc0062d246074454140
  bbox:
  - -112.462956
  - 34.542614
  - -112.462696
  - 34.542698
publishable: false
footprint_problem: complex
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

# 78003217 — Blumberg House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: duplicate candidate across neighbouring houses, awaiting re-judge. No judge scores claimed.

## Evidence

1900 Victorian melange wood house: asymmetrical massing, irregular plan, polygonal roofs with cresting, half-timbering/shingles/dentils/spindles/jigsaw brackets, front curved porch with columns, corner turret-like bay with conical/polygonal cap, front gable with decorative windows, brick chimney. Inventory text + front photo viewed.

## Match decision

Chosen GERS `d8c6e51a-f253-4af7-9a10-5cbb1e0787b0` v2, score 22.1, dist 17.9 m,
area 221.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 221.4m2 at 17.9m, anchor latitude matches NRHP point; also candidate for Drake/Morin neighbours, identity_held duplicate-claim. Modelled house within footprint, openings on modelled walls.
Anchor = footprint ring vertex-mean (-112.46282600, 34.54265600), never the NRHP point [-112.46315087399995, 34.54265325000006].

## Model / stages / palette / heights

1. Massing: modelled 14×19 m block on footprint axes (u at 180°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.78, 0.7, 0.58, 1], roof [0.4, 0.34, 0.3, 1], accent [0.24, 0.22, 0.2, 1], texture siding — from evidence, not generic tan.

Heights eave 6.4 m / total 9.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): long side walls given regular two-floor Victorian window rhythm (plus rear), dentil course, half-timbering and decorative arched window on the front gable, porch spindle rail, turret cresting finial. Duplicate-GERS identity still held.

## Judge reviews

# Judge — 78003217 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: duplicate-claim footprint also candidate for neighbours; long side wall blank vs Victorian bay/window rhythm
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Corner turret with conical cap, curved/front porch, cross-gables, chimney and shingle/siding palette capture Blumberg melange. Half-timbering, dentils, cresting and decorative gable windows are lost; identity held on duplicate GERS claim.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: duplicate-claim footprint also candidate for neighbours; long side wall still sparse vs Victorian bay/window rhythm
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Side/rear rhythm, dentils, half-timbering, spindle rail and turret finial improve stage-3; turret conical cap and curved porch legible, openings regular. Identity cap honest.
