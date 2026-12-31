---
nrhp_ref: '04001333'
name: Antioch Dependent School District
state: oklahoma
county: garvin
city: Elmore City
address: 0.5 mi. W of jct of Antioch Rd and OK 74
gers_id: 83cb424a-baea-4cf1-9ed4-6a3fe35af7ed
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held merged with 2003
  metal building, school sub-block only
lon: -97.41222684
lat: 34.72501669
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001333
sculpt: sculpt.py
anchor:
  lon: -97.41222684
  lat: 34.72501669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d46b824625a58c0b6aadb8fca5c41406f073422625a58c09fb6fc76c85c414004e44ba8605a58c0b1f3db7cc85c414046bcd0b7605a58c0220e23ced45c4140f1ce4653625a58c010d143c8d45c414057f3774a625a58c0af6b6a8fcd5c41408cef3092625a58c01aac938ecd5c41406e916a8e625a58c08c2b2e8eca5c41402d46b824625a58c0b6aadb8fca5c4140
  bbox:
  - -97.4122663
  - 34.7248677
  - -97.4121495
  - 34.7252443
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held merged with
    2003 metal building, school sub-block only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001333 — Antioch Dependent School District #15

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 red-brick two-room school, concrete foundation, gabled asphalt roof with drop-wing break at south stage, wood-siding gables with large louvered vents, west facade large porch on four steel columns with two original doors with transoms, three paired 6/6 windows west, ribbon windows east, north exit door. Photos 1-3 viewed; 2003 metal building north is noncontributing.

## Match decision

Chosen GERS `83cb424a-baea-4cf1-9ed4-6a3fe35af7ed` v4, score 34.9, dist 5.1 m,
area 383.8 m², sources Microsoft ML Buildings. score34.9 dist5.1; footprint 384m2 merged school+2003 metal building north; school modelled as south ~7x20m sub-block, identity_held merged.
Anchor = footprint ring vertex-mean (-97.41222684, 34.72501669), never the NRHP point
(-97.41209452199996, 34.724999153000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 3.6 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/2.5/2.5/3/2 = 2.60; Verdict: HELD.
Largest discrepancy: merged footprint with 2003 metal building; west porch on steel columns and paired 6/6 + east ribbon windows barely read in render.
Fix: Four thicker steel porch columns with porch entablature/steps; west windows recast as three true pairs, east ribbon as continuous glazed band with mullions, louvered gable vents both ends. Merged footprint with 2003 metal building unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 04001333 Antioch Dependent School District #15
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged footprint with 2003 metal building; west porch on steel columns and paired 6/6 + east ribbon windows barely read in render.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Gabled brick school mass and drop-wing break present, but openings sparse and porch identity weak. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: louvered gable vents weak; windows regular where coded, no invented dormers/chimneys; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged footprint with 2003 metal building unchanged; porch/paired/ribbon windows now read.
footprintProblem: merged
