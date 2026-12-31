---
nrhp_ref: '76000382'
name: Palace Station District
state: arizona
county: yavapai
city: Prescott
address: 23 mi. S of Prescott in Prescott National Forest
gers_id: e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.40985668
lat: 34.37670587
eave_height_m: 3.2
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000382
sculpt: sculpt.py
anchor:
  lon: -112.40985668
  lat: 34.37670587
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000048b945aa391a5cc0617715ad373041409a0d8d823b1a5cc012baf0283a304140ab8ceb843c1a5cc0723e2b1f383041408fd838ac3a1a5cc02c3c79a23530414048b945aa391a5cc0617715ad37304140
  bbox:
  - -112.4099438
  - 34.3766368
  - -112.4097696
  - 34.3767749
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000382 — Palace Station District

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: named candidate, awaiting re-judge. No judge scores claimed.

## Evidence

Palace Station: one-story horizontal-log cabin/stage station, gabled shake roof with wide eaves, front (north) door and small windows, log ends at corners, stone foundation. Photos front+northwest corner viewed. District record but single station building modelled.

## Match decision

Chosen GERS `e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c` v1, score 38.1, dist 20.9 m,
area 118.6 m², sources ['OpenStreetMap']. Named 'Palace Station' score 38.1, 118.6m2 at 20.9m, name convergence; identity_held distance.
Anchor = footprint ring vertex-mean (-112.40985668, 34.37670587), never the NRHP point [-112.40973375399994, 34.376466246000064].

## Model / stages / palette / heights

1. Massing: modelled 13.3×9 m block on footprint axes (u at -39°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.4, 0.28, 0.18, 1], roof [0.34, 0.26, 0.18, 1], accent [0.16, 0.14, 0.12, 1], texture log — from evidence, not generic tan.

Heights eave 3.2 m / total 4.7 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): roof pitch/eaves reduced (total 5.4 to 4.7 m, overhang 0.65 to 0.42 m), alternating log-end corners at all four corners, stone foundation proud of log walls. Footprint remains the named Palace Station match; plan size unchanged from footprint.

## Judge reviews

# Judge — 76000382 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: roof pitch/eaves exaggerated and 13.3x9m plan reads large for cabin; log-end corners and stone foundation weak
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Horizontal-log walls with banding, gabled shake roof, small windows and named Palace Station footprint converge. Front door/window rhythm sparse. District record modelled as single station, correctly not inventing outbuildings.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3/3.5/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: roof still dominates the log cabin and documented front/rear porches are not legible; 13.3x9m plan reads large
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Reduced pitch/eaves, alternating log-end corners and proud stone foundation are real gains vs stage-3; small windows regular, log palette correct. No unevidenced chimney/dormer.
