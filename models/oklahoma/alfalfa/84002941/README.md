---
nrhp_ref: '84002941'
name: Aline IOOF Lodge No. 263
state: oklahoma
county: alfalfa
city: Aline
address: Off Main and Broadway
gers_id: 3e6fa274-080a-4297-8320-ef3934c2a204
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held assumptive nearest
lon: -98.44983187
lat: 36.50993078
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002941
sculpt: sculpt.py
anchor:
  lon: -98.44983187
  lat: 36.50993078
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bbd7a436cc9c58c0a7689bd14541424020fcd52dcc9c58c049f60835434142405835adb9c89c58c0a227655243414240106f42c6c89c58c0b8431e1c4741424010f97832c99c58c0d085ec1747414240f29ab22ec99c58c0ad9b9ceb45414240bbd7a436cc9c58c0a7689bd145414240
  bbox:
  - -98.4499642
  - 36.5098635
  - -98.4497513
  - 36.5099826
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held assumptive nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002941 — Aline IOOF Lodge No. 263

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1930 two-story flat-roof plains commercial red-brick lodge 65x35ft, crenellated rusticated roofline, south second story four paired double-hung windows soldier lintels rowlock stringcourse sill, first floor three recessed entranceways with fixed windows and transom lights, west second story two windows partly white-painted, 15ft rear addition, 1930 IOOF marker. Photos 1-2 viewed.

## Match decision

Chosen GERS `3e6fa274-080a-4297-8320-ef3934c2a204` v4, score 32.2, dist 7.8 m,
area 175.4 m², sources Microsoft ML Buildings. identity_held assumptive nearest 7.8m score32.2; 175m2 19x13m vs documented 19.8x10.7m plus rear addition; size convergence.
Anchor = footprint ring vertex-mean (-98.44983187, 36.50993078), never the NRHP point
(-98.44980341299998, 36.50979532500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 7.0 m / total 7.7 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3/3/3.5/3 = 3.20; Verdict: HELD.
Largest discrepancy: assumptive identity; four paired upper windows and crenellated rusticated roofline read weak, rear addition unclear.
Fix: Four upper windows recast as true pairs with soldier-lintel bands, crenellation enlarged and carried around all four parapets, rusticated band thickened, IOOF marker panel enlarged (lettering not modelled), rear addition given roof cap and north windows/door. Assumptive identity unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 84002941 Aline IOOF Lodge No. 263
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: assumptive identity; four paired upper windows and crenellated rusticated roofline read weak, rear addition unclear.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 65x35ft two-story red-brick block, three recessed entrances/transoms and stringcourse present, size convergence good. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: crenellation blocks present but small; IOOF marker lettering absent; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity unchanged; paired windows/crenellation/rear addition now read, mean below pass bar.
footprintProblem: none
