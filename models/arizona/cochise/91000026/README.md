---
nrhp_ref: '91000026'
name: Naco Border Station
state: arizona
county: cochise
city: Naco
address: 106 D St.
gers_id: 5fa9cabb-5d29-4393-8c9e-77fa9614d671
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.94817202
lat: 31.33486737
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000026
sculpt: sculpt.py
anchor:
  lon: -109.94817202
  lat: 31.33486737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e36025d5ad7c5bc0e4a9fd8cc1553f40ff25a94cb17c5bc07336d373c1553f40644ada43b17c5bc0aa7a9ee4b3553f40b3525271ad7c5bc06eec2301b4553f407291d673ad7c5bc0a2d9d028b8553f40d12346cfad7c5bc04edb7525b8553f40e36025d5ad7c5bc0e4a9fd8cc1553f40
  bbox:
  - -109.9483215
  - 31.3347762
  - -109.9480861
  - 31.3349846
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000026 — Naco Border Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1936 Pueblo Revival border station, 2-story stucco/wood, flat roofs, battered rounded parapet walls, stepped-back second floor, terraces/verandas, vigas/latias, canales, hewn lintels, porte cochere front, decorative ladder (Section 7 + photo 1 viewed).

## Match decision

Chosen GERS `5fa9cabb-5d29-4393-8c9e-77fa9614d671` v1, score 33.2, dist 6.8 m,
area 474.6 m², sources OpenStreetMap, name None.
nearest 474.6m2 at 6.8m score 33.2 assumptive; rejected CBP-named 391.8m2 at 23.9m (later/adjacent) and long thin porte-cochere footprint north. Identity: identity_held: assumptive nearest.
Anchor = footprint ring vertex-mean (-109.94817202, 31.33486737), never the NRHP point
([-109.94839218999999, 31.334902105000026]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.2×22.9 m block on footprint axes
   (u at -179.5°, front at +v), roof form per evidence (flat).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.85, 0.76, 0.62, 1], roof [0.62, 0.36, 0.26, 1], accent [0.3, 0.2, 0.14, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): true stepped-back second floor (lower storey + terrace with battered parapet/veranda rail, inset upper walls with openings on upper walls, undulating upper parapet); pale flat roofs; porte-cochere as thick stucco slab on four battered piers with viga ends; canales, upper vigas, ladder to upper roof. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 6.8 m / total 7.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 91000026 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3/3.5/3/3 = 3.10
Verdict: HELD
Largest discrepancy: stepped-back second floor, battered rounded parapets and terraces are barely expressed; porte-cochere is a thin slab on two posts
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Two-storey stucco mass, flat roofs, vigas, ladder and porte-cochere are present in code/render, but the photo's strongly stepped Pueblo Revival composition, parapets, canales and verandas do not read. Exposed red flat-roof planes dominate. Match is assumptive nearest.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular; ladder/vigas present, signage absent appropriately, parapet silhouette missing.

## Re-judge (stage-5, independent)

Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest identity and upper-storey openings/parapet detail still small against strongly stepped photo composition
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: True stepped-back second floor with terrace, battered parapet/veranda rail, inset upper walls, undulating upper parapet, pale flat roofs, porte-cochere on four battered piers, canales/vigas/ladder now read. Still boxy/square in render versus photo, openings sparse, match assumptive nearest (33.2, 6.8 m); below pass mean.

Regression/detail check: vs stage-3: red roof planes gone, porte-cochere no longer thin slab, openings regular; ladder/vigas evidence-based, no signage invented. No regression.
