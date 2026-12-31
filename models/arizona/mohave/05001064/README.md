---
nrhp_ref: '05001064'
name: Oatman Drug Company Building
state: arizona
county: mohave
city: Oatman
address: 1 Main St.
gers_id: 9537df2e-1c6a-46ba-b2fa-1d547f11d71c
overture_version: 1
status: finished
held_reason: null
lon: -114.38261997
lat: 35.02589485
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001064
sculpt: sculpt.py
anchor:
  lon: -114.38261997
  lat: 35.02589485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003cf0d69e7e985cc05b56067a4d834140795677d17c985cc0af88ab144c834140f7c54a717a985cc03aafb14b54834140f69100da7b985cc0d4e3086355834140c0023d797d985cc0666e19cb4f83414084d0e6dd7d985cc00dc7f319508341403cf0d69e7e985cc05b56067a4d834140
  bbox:
  - -114.3827283
  - 35.0257593
  - -114.3824733
  - 35.0260433
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001064 — Oatman Drug Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

120x30ft two-story Western vernacular wood/tin building, boomtown false front (clapboard, corbels/moulding) beyond front gable, corrugated-tin front-gable roof, board-and-batten/clapboard walls, storefront bay windows 3/3 with single-light side bays + transoms, swinging entrance doors, 1/1 wood windows, wrap-around first-story porch on 4x4 posts with corbels, second-story balcony on Main St facade with corrugated-tin roof and wood railing, 2/2 balcony door beside 4/4 window. Photos 1-3 viewed.

## Match decision

Chosen GERS `9537df2e-1c6a-46ba-b2fa-1d547f11d71c` v1, score 36.3, dist 3.7 m,
area 289.9 m², sources OpenStreetMap.
Chosen 289.9m2 (30.8x11.1m) score36.3 dist3.7m: 120x30ft plan convergence. Point-in 122.5m2 segment (23.2x6.6m) explicitly rejected as partial/adjacent strip, too narrow for 30ft width.
Anchor = footprint ring vertex-mean (-114.38261997, 35.02589485), never the NRHP point
(-114.38266656699994, 35.025936423000076). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.8×11.1 m block on footprint axes (u at 64.5°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): wrap-around porch carried around the false-front end, balcony posts/corbels/railing completed, projecting storefront bay windows and upper 1/1 rhythm on the long Main St wall, false-front corbels and sign band. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.8 m / total 8.6 m from form stories + photo proportion.
Palette wall [0.52, 0.44, 0.36, 1] / roof [0.55, 0.56, 0.58, 1] / accent [0.3, 0.24, 0.18, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 05001064 Oatman Drug Company Building (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: wrap-around porch, second-story balcony and storefront are not legible on the long Main St elevation in the render
footprintProblem: none

## Critique
120x30 ft plan convergence and false-front/gable idea are sound, but the long elevation is largely blank, balcony railing/posts/corbels and bay-window storefront rhythm do not read, and wood/tin material is a flat tan/grey. No signage lettering (acceptable) but the boomtown front needs stronger corbel/moulding silhouette.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: wood/tin material remains flat tan/grey and sign lettering is absent (band only)
footprintProblem: none

### Critique
Wrap-around porch carried around the false-front end, completed balcony posts/corbels/railing, projecting storefront bays and upper 1/1 rhythm on the long Main St wall now make the 120x30 ft boomtown building recognisable against the photos. False-front corbels/sign band strengthen the silhouette; palette is the weakest element.

### Regression / detail check
Vs stage-3: clear improvement, regular bay rhythm, no irregular overlapping windows. Balcony/porch posts duplicate some stage-3 posts in code but read as one system in render; no unevidenced complexity.
