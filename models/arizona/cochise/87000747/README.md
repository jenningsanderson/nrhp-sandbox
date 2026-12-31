---
nrhp_ref: '87000747'
name: Wilson, J. C., House
state: arizona
county: cochise
city: Willcox
address: 258 E. Maley
gers_id: fad68ed7-0b23-4199-96df-9f455e005e51
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.82605878
lat: 32.25071012
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000747
sculpt: sculpt.py
anchor:
  lon: -109.82605878
  lat: 32.25071012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007cc15dacde745bc02338899c192040409a4a9a9adf745bc0779e78ce162040401228ac9edd745bc0c00ef7ec14204040bffedab0dc745bc00068debb172040407cc15dacde745bc02338899c19204040
  bbox:
  - -109.8261477
  - 32.2506386
  - -109.8259699
  - 32.2507816
publishable: false
footprint_problem: none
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

# 87000747 — Wilson, J. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

ca.1900 Queen Anne adobe/stucco, 1 story, 30x45 ft, medium cross-gable roof 2 chimneys, boxed cornice, 1/1 DH stucco surround shouldered lintel + bay window, off-center recessed door multiple lights, open recessed porch no rail (inventory form + photo).

## Match decision

Chosen GERS `fad68ed7-0b23-4199-96df-9f455e005e51` v1, score 2.1, dist 37.9 m,
area 141.8 m², sources OpenStreetMap, name None.
only candidate near: 141.8m2 at 37.9m (score 2.1), area matches 30x45ft; NRHP point apparently offset; assumptive. Identity: identity_held: point offset, verify.
Anchor = footprint ring vertex-mean (-109.82605878, 32.25071012), never the NRHP point
([-109.82628521199996, 32.25108140000003]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×13.0 m block on footprint axes
   (u at -119.5°, front at +v), roof form per evidence (gable_v).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): bay given cap roof, trim band and glass on the bay's own front/side walls; recessed porch roof/posts at door; shouldered lintels over front windows. Identity remains unverified (only candidate 37.9 m away) — geometry cannot resolve it. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.8 m / total 6.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000747 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity unverified: only candidate is 37.9 m away with score 2.1, so footprint assignment may be the wrong house
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Cross-gable roof, two chimneys, stucco walls, bay projection and recessed porch/door match the inventory description. That form evidence cannot overcome the weak match: NRHP point offset is assumed, not demonstrated. Bay reads as a plain box.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular; chimneys correct in count, bay silhouette crude but not over-complicated.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity unverified: only candidate 37.9 m away, score 2.1; footprint assignment may be wrong house
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Bay now has cap roof, trim and glass on its own walls, recessed porch roof/posts and shouldered lintels added; cross-gable, two chimneys and stucco match inventory. Geometry fix does not resolve weak match; NRHP point offset remains assumed, not demonstrated.

Regression/detail check: vs stage-3: openings regular, chimney count correct, bay no longer plain box; no complexity without evidence, no signage/statue issue.
