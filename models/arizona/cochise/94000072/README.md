---
nrhp_ref: '94000072'
name: Oasis Court
state: arizona
county: cochise
city: Benson
address: 363 W. 4th St.
gers_id: 05b97774-bfa1-4dc9-915f-2954f8df4e0e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.30084803
lat: 31.9689632
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000072
sculpt: sculpt.py
anchor:
  lon: -110.30084803
  lat: 31.9689632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a9ed708541935bc073a5f9be13f83f407f260c1442935bc01d0247020df83f40a97a432b41935bc03b63a93f0cf83f40f06ec04241935bc012bc218d0af83f40a3a6029340935bc08a7cf20b0af83f40ebb424f63f935bc0d9e66b3b12f83f40a9ed708541935bc073a5f9be13f83f40
  bbox:
  - -110.3009081
  - 31.9689033
  - -110.3007789
  - 31.9690513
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

# 94000072 — Oasis Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

Oasis Court auto court: 3 one-story Pueblo Revival buildings, parapeted irregular rounded stucco walls, flat/sloped roofs, 9-light casement front, doors to sleeping rooms, beige/dark brown trim, neon sign (Section 7 + photo 1). Modelled nearest parapet building only; U-shaped sleeping building not in footprint set near point.

## Match decision

Chosen GERS `05b97774-bfa1-4dc9-915f-2954f8df4e0e` v1, score 13.4, dist 26.6 m,
area 122.2 m², sources OpenStreetMap, name None.
only candidate near: 122.2m2 at 26.6m score 13.4; assumptive, partial complex. Identity: identity_held: partial complex, assumptive.
Anchor = footprint ring vertex-mean (-110.30084803, 31.96896320), never the NRHP point
([-110.30108387599995, 31.96921205800004]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×9.7 m block on footprint axes
   (u at -105.8°, front at +v), roof form per evidence (flat).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.86, 0.79, 0.66, 1], roof [0.62, 0.36, 0.26, 1], accent [0.32, 0.22, 0.16, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): detached sign replaced by neon sign panel mounted on front parapet on supports (lettering not modelled); irregular undulating parapet + rounded corners + dark-brown trim line over pale rolled-composition roof; regular room-bay door/casement rhythm. One of three court buildings only. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.6 m / total 4.3 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000072 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: only one of three auto-court buildings modelled from an assumptive footprint; blank sign panel floats detached from the building
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Parapeted stucco block, flat roof and row of room doors/windows suggest the Pueblo Revival court building. Irregular rounded parapet walls, beige/dark-brown trim and neon sign lettering are absent, exposed red roof dominates, and the U-shaped sleeping building is missing.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Door/window rhythm regular; sign silhouette present but blank/detached, no lettering invented.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: only one of three auto-court buildings modelled from assumptive footprint (26.6 m, score 13.4); U-shaped sleeping building missing
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Detached sign replaced by neon panel mounted on front parapet (lettering not modelled), irregular undulating parapet/rounded corners, dark-brown trim over pale rolled roof, regular room door/casement rhythm. Partial complex and assumptive identity cap footprint fit.

Regression/detail check: vs stage-3: red roof and floating sign fixed, door/window rhythm regular, signage silhouette evidenced without invented lettering. No regression.
