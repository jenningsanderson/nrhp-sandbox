---
nrhp_ref: '100001592'
name: Beaty School
state: oklahoma
county: garvin
city: Pauls Valley
address: Cty. Rd. 3210 at Royal Oaks Rd.
gers_id: 9c265a6a-29b8-4198-950c-753529e0bfb5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.28260203
lat: 34.72066218
eave_height_m: 3.7
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001592
sculpt: sculpt.py
anchor:
  lon: -97.28260203
  lat: 34.72066218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b35a05d6165258c01d1abbe93b5c4140601dc70f155258c005aadac93b5c414060efb4eb145258c0afad4445415c4140dd9497a1165258c09d9e7763415c414048ecc9b2165258c027ea16cb3e5c41401e8425c3165258c0bca9edcb3e5c4140b35a05d6165258c01d1abbe93b5c4140
  bbox:
  - -97.2826438
  - 34.7205746
  - -97.2825269
  - 34.7207455
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 100001592 — Beaty School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 wood-frame Craftsman two-classroom school 58x28ft, drop siding, low-pitched side-gable asphalt roof, wide open eaves exposed rafters, triangular knee braces, small west cross-gable over wide central porch with two doors with transoms, flanking paired small 4x4 windows west, six tall 9x9 windows east (ribbon reduced 1969), blank south gable, concrete stem wall. Text read in full; Photos PDF is 2KB stub/not digitized, text-only.

## Match decision

Chosen GERS `9c265a6a-29b8-4198-950c-753529e0bfb5` v4, score 90.0, dist 0.0 m,
area 180.4 m², sources Microsoft ML Buildings. score90 point-in-footprint, 180m2, 10.7x18.9m vs documented 8.5x17.7m plus porch; confident.
Anchor = footprint ring vertex-mean (-97.28260203, 34.72066218), never the NRHP point
(-97.28255999999999, 34.72067000000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 3.7 m / total 5.4 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3/3/3/3.5 = 3.20; Verdict: HELD.
Largest discrepancy: text-only evidence and footprint wider than documented 58x28ft; six tall east 9x9 windows and west paired windows do not read at documented rhythm.
Fix: Six tall east windows enlarged to a regular rhythm, west paired small windows enlarged, eave brackets/rafter tails both long sides, bigger porch knee braces, thicker stem wall and porch beam. Text-only evidence and wider-than-documented footprint unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 100001592 Beaty School
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: text-only evidence and footprint wider than documented 58x28ft; six tall east 9x9 windows and west paired windows do not read at documented rhythm.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Low side-gable, cross-gable porch mass and stem wall fit Craftsman school; knee braces/rafters thin. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: porch/cross-gable silhouette correct; no spurious chimney/dormer; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: text-only evidence and wider footprint unchanged; documented window rhythm now reads, mean below pass bar.
footprintProblem: too-big
