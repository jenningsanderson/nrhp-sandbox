---
nrhp_ref: '94000076'
name: Redfield--Romine House
state: arizona
county: cochise
city: Benson
address: 146 E. 6th St.
gers_id: 47f3d1c0-00da-430a-86cf-ff96aa1d9d59
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.29729078
lat: 31.96645443
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000076
sculpt: sculpt.py
anchor:
  lon: -110.29729078
  lat: 31.96645443
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b4eace6e08935bc0b5b63a4a6ff73f4013ab50ee08935bc007a0ac7367f73f40b54fc76306935bc0f60ce19865f73f400f25ff3806935bc065bc523b68f73f40ebf2f79c05935bc054f53cc967f73f40fdbca94805935bc0935c59fd6cf73f40b4eace6e08935bc0b5b63a4a6ff73f40
  bbox:
  - -110.2974201
  - 31.966394
  - -110.2971975
  - 31.9665419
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

# 94000076 — Redfield--Romine House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1890s Colonial Revival wood house: square plan, pyramidal roof ventilated front gablet, central panel door leaded glass, paired 1/1 DH windows, front veranda Queen Anne turned posts/brackets/spindles, wood tongue-groove siding, composition shingles, 1932 rear addition (Section 7 + photo).

## Match decision

Chosen GERS `47f3d1c0-00da-430a-86cf-ff96aa1d9d59` v4, score 11.0, dist 29.0 m,
area 234.8 m², sources Microsoft ML Buildings, name None.
nearest 234.8m2 at 29.0m score 11.0, no candidate <=25m; assumptive nearest, oversize incl. addition. Identity: identity_held: assumptive nearest.
Anchor = footprint ring vertex-mean (-110.29729078, 31.96645443), never the NRHP point
([-110.29771810699998, 31.966486987000053]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6×18.6 m block on footprint axes
   (u at -102.3°, front at +v), roof form per evidence (pyramid).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture clapboard.
5. Fix round (stage-5, = candidate): square 11x11 m main plan under pyramidal roof/gablet, oversize explained by lower narrower rear addition with own roof/openings; leaded light over central door. Assumptive nearest identity remains. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.7 m / total 6.4 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000076 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest footprint 29 m away and oversize (234.8 m2); square plan rendered as a long 13.6x18.6 m rectangle
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Pyramidal roof, front gablet/dormer, veranda with posts/rail and clapboard walls match the photo. Plan proportions and identity are the problem: rear addition may explain size but is not modelled as such, and paired windows/leaded door are simplified.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular; gablet/chimney silhouette plausible, no invented signage.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive nearest footprint 29.0 m away, oversize 234.8 m2; identity unverified
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Square 11x11 m main plan under pyramidal roof/gablet with lower narrower rear addition explaining oversize, leaded light over central door, veranda posts/rail and clapboard now match photo/Section 7 better. No candidate <=25 m, so footprint fit capped despite geometry fix.

Regression/detail check: vs stage-3: plan proportions corrected, windows regular, gablet/chimney/veranda silhouette plausible, no invented signage. No regression.
