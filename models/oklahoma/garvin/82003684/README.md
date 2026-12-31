---
nrhp_ref: '82003684'
name: Hargis-Mitchell-Cochran House
state: oklahoma
county: garvin
city: Wynnewood
address: 204 E. Robert S. Kerr
gers_id: 8f4f9f8d-32f1-4fd0-8856-6c639b96dfae
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held assumptive nearest
lon: -97.16897683
lat: 34.64324393
eave_height_m: 3.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003684
sculpt: sculpt.py
anchor:
  lon: -97.16897683
  lat: 34.64324393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003dadecccce4a58c07080f4a853524140fb479517cf4a58c044c18c2958524140b8c260a3d14a58c032fa76b757524140f450db86d14a58c02195bd00565241401e46521cd14a58c0ec0b321356524140241d2feed04a58c029305349535241403dadecccce4a58c07080f4a853524140
  bbox:
  - -97.1690453
  - 34.6431667
  - -97.1688721
  - 34.6433155
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held assumptive nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003684 — Hargis-Mitchell-Cochran House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1901 Green Leaf bungalow, solid brick walls to second story, dark cedar-shingle second/attic stories, large front principal gable over living/master, multi-paned and stained-glass sashes, bayed stair landing west and dining bay east, front porch left, central chimney serving three fireplaces. Photos 1-3 viewed.

## Match decision

Chosen GERS `8f4f9f8d-32f1-4fd0-8856-6c639b96dfae` v4, score 22.1, dist 17.9 m,
area 196.5 m², sources Microsoft ML Buildings. identity_held assumptive nearest 17.9m score22.1, 196m2 house footprint north of street point, margin over next candidate; size fits 3500sqft multi-story house.
Anchor = footprint ring vertex-mean (-97.16897683, 34.64324393), never the NRHP point
(-97.16906307099998, 34.643013120000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 3.4 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/2.5/2.5/2.5/2.5 = 2.60; Verdict: HELD.
Largest discrepancy: assumptive nearest identity (score 22.1); dark cedar-shingle upper stories not differentiated from brick and bay windows/porch read weakly under oversized roof.
Fix: Upper stories overlaid in dark shingle material distinct from brick first story (incl. front gable field), roof overhang reduced, east/west bays enlarged with two window levels and caps, porch columns/rail/roof strengthened, stained-glass front windows enlarged. Assumptive identity unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 82003684 Hargis-Mitchell-Cochran House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: assumptive nearest identity (score 22.1); dark cedar-shingle upper stories not differentiated from brick and bay windows/porch read weakly under oversized roof.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Front principal gable, porch and central chimney present; stained/multi-pane sash detail thin. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: central chimney present; window shapes regular, no invented turret; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: assumptive identity unchanged; dark shingle upper stories/bays/porch now differentiated.
footprintProblem: none
