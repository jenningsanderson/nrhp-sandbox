---
nrhp_ref: '87000746'
name: Morgan House
state: arizona
county: cochise
city: Willcox
address: 2442 E. Maley
gers_id: e46ad283-dc27-41f1-b39c-30475691ac5c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.83035601
lat: 32.25129933
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000746
sculpt: sculpt.py
anchor:
  lon: -109.83035601
  lat: 32.25129933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000cf9b2f9b25755bc0d25dc8d92a2040400b2d46b824755bc0448f73f62920404034362a2625755bc0d3abb7bc28204040bed7b56224755bc0c88d6cf8272040407d8f9f3223755bc019dc7b5d2b204040be4d7ff623755bc025fac6212c20404082bc68d924755bc01f0945042d204040cf9b2f9b25755bc0d25dc8d92a204040
  bbox:
  - -109.8304203
  - 32.2512198
  - -109.8302733
  - 32.2513738
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000746 — Morgan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

ca.1888 Queen Anne wood-frame, 30x30 ft, truncated hip roof, 1 chimney right side metal cap, boxed cornice, 2/1 DH windows plain lintel/lugsills, central door 1 light, open porch turned posts with wood brackets, clapboard corner boards (inventory form + photo; address 242 E Maley on form).

## Match decision

Chosen GERS `e46ad283-dc27-41f1-b39c-30475691ac5c` v1, score 33.4, dist 6.6 m,
area 118.2 m², sources OpenStreetMap, name None.
nearest 118.2m2 at 6.6m, score 33.4 just under 34; assumptive nearest with matching road (E Maley). Identity: identity_held: assumptive nearest.
Anchor = footprint ring vertex-mean (-109.83035601, 32.25129933), never the NRHP point
([-109.83037091799997, 32.251164397000025]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×13.3 m block on footprint axes
   (u at -30.5°, front at +v), roof form per evidence (hip).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture clapboard.
5. Fix round (stage-5, = candidate): plan squared to 10.2x10.2 m (documented 30x30 ft plus porch/addition); truncated hip with flat cap; boxed cornice, corner boards, turned-post collars, three regular side windows per side. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.6 m / total 6.2 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000746 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: 30x30 ft square house rendered as an elongated 11.0x13.3 m block with a full hip rather than a clearly truncated hip
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Clapboard walls, chimney with cap and open porch with posts are present, and the nearest footprint is on the matching road. Plan proportions are stretched versus the documented square plan, side windows are sparse/clipped in render, and turned-post brackets/corner boards are not legible.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular where visible; porch/chimney silhouette broadly right, no invented ornament.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest identity (score 33.4, 6.6 m) and plan still reads elongated in render despite squaring to 10.2x10.2 m
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Truncated hip with flat cap, boxed cornice, corner boards, turned-post collars, chimney with cap and three regular side windows now read; clapboard palette right. Mean still below bar and identity is assumptive nearest on matching E. Maley road, so cannot pass on geometry alone.

Regression/detail check: vs stage-3: side windows larger/regular, porch/chimney silhouette retained, no invented ornament or signage. No regression.
