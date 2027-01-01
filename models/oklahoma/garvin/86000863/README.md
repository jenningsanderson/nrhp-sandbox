---
nrhp_ref: '86000863'
name: Santa Fe Depot of Lindsay
state: oklahoma
county: garvin
city: Lindsay
address: 120 N. Main
gers_id: 44e80cf9-a072-434c-aa36-e0f5093363d9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held truncated footprint;
  stage-5 extended to documented 175ft length, west extension inferred
lon: -97.6027955
lat: 34.83744628
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000863
sculpt: sculpt.py
anchor:
  lon: -97.6027955
  lat: 34.83744628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000096f0df976658c02ff2fcb3306b41405781b5c5906658c02ff834272f6b414086c03687906658c0cfb5792d326b41402fd571a1976658c039f06ab9336b41400096f0df976658c02ff2fcb3306b4140
  bbox:
  - -97.6030197
  - 34.8373765
  - -97.6025713
  - 34.837516
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held truncated footprint;
    stage-5 extended to documented 175ft length, west extension inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000863 — Santa Fe Depot of Lindsay

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Single-story white clapboard Santa Fe depot approx 30x175ft, pitched wood-shingle roof exposed eaves/brackets, two corbelled brick chimneys eastern half, east facade doors/windows with gable lintels, Santa Fe logo/LINDSAY lettering (not modelled), south side three large batten freight doors west half, paired windows and doors east half. Photos 8-11 viewed.

## Match decision

Chosen GERS `44e80cf9-a072-434c-aa36-e0f5093363d9` v4, score 32.9, dist 7.1 m,
area 411.0 m², sources Microsoft ML Buildings. identity_held: nearest score32.9 dist7.1, 411m2 40x10m rectangle vs documented 53x9.1m (truncated ML footprint); southern 628m2 irregular candidate rejected as depot+adjacent; modelled footprint length.
Anchor = footprint ring vertex-mean (-97.60279550, 34.83744628), never the NRHP point
(-97.60284826799995, 34.83734026700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -8°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 3.4 m / total 5.2 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/2.5/2.5/3.5/2 = 2.70; Verdict: HELD.
Largest discrepancy: truncated footprint 40m vs documented 175ft (53m) length; freight doors, paired windows and LINDSAY/Santa Fe lettering sparse/absent.
Fix: Depot extended west from 40m truncated footprint to documented ~53m (175ft) length (extension placement inferred, flagged); three large south freight doors, paired windows south-east/north, end + south sign panels enlarged (lettering not modelled), platform and eave brackets extended.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 86000863 Santa Fe Depot of Lindsay
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: truncated footprint 40m vs documented 175ft (53m) length; freight doors, paired windows and LINDSAY/Santa Fe lettering sparse/absent.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long white clapboard depot, pitched roof and two chimneys correct in type. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: two corbelled chimneys present; signage missing, openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: truncated footprint unchanged, west extension inferred; documented 175 ft length/freight doors/sign panels now present, lettering absent.
footprintProblem: too-small
