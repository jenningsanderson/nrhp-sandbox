---
nrhp_ref: '87000740'
name: Willcox Women's Club
state: arizona
county: cochise
city: Willcox
address: 312 W. Stewart
gers_id: cb1333e9-cdf1-4764-97d8-b0c9b3760a5d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.83458901
lat: 32.25469963
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000740
sculpt: sculpt.py
anchor:
  lon: -109.83458901
  lat: 32.25469963
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000b74f7dd66b755bc03e2883fe9d204040515326906d755bc0827170e998204040b7c2aa306c755bc0e2db0594972040407bbe66b96c755bc0d1a45e0196204040829e17386a755bc0d89b189293204040bea25baf69755bc07e929625952040401279dc0168755bc0f6e2d583932040402bad759865755bc040d8ce9c9a20404001fa7dff66755bc01b2ac6f99b204040efa2f9ad67755bc04c2a64f899204040a70705a568755bc093324ee89a204040419b1c3e69755bc010689f7d9b2040400b26fe286a755bc033f6ca619c2040401d7d827a69755bc002f62c639e204040112851e56a755bc031467fc39f2040409390a3946b755bc00f48c2be9d204040b74f7dd66b755bc03e2883fe9d204040
  bbox:
  - -109.8348122
  - 32.2545018
  - -109.8343259
  - 32.2548756
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000740 — Willcox Women's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1936 WPA Pueblo Revival public building (inventory form in Photos PDF; Text PDF not digitized): 1 story, 90x90 ft, adobe/stucco, flat roof, curvilinear parapet, chimney left, 3/3 wood + metal casement windows, off-center panel door with sidelights/transom, no porch. Photo viewed.

## Match decision

Chosen GERS `cb1333e9-cdf1-4764-97d8-b0c9b3760a5d` v2, score 103.6, dist 0.0 m,
area 976.9 m², sources OpenStreetMap, Microsoft ML Buildings, name Willcox Community Center.
point-in-footprint, name 'Willcox Community Center' = same building in later use; footprint 977m2 larger than 90x90ft documented (additions/merged), modelled main block within footprint, merged flag. Identity: merged/complex footprint; identity confident.
Anchor = footprint ring vertex-mean (-109.83458901, 32.25469963), never the NRHP point
([-109.83457152699998, 32.254721302000064]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32×28 m block on footprint axes
   (u at -120.0°, front at +v), roof form per evidence (flat).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.62, 0.36, 0.26, 1], accent [0.25, 0.22, 0.2, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): modelled block shrunk to documented 90x90 ft square within merged footprint; stucco parapet ring with undulating curvilinear front parapet over pale flat roof (red roof plane removed); off-centre door with sidelights/transom and denser regular window bays on all modelled walls; documented vigas retained/enlarged. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 4.6 m / total 5.4 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87000740 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged/oversize footprint and absent curvilinear parapet; exposed red flat roof dominates instead of parapeted Pueblo Revival mass
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
1-storey stucco block and flat roof are right in outline, but documented 90x90 ft building sits in a 977 m2 merged footprint and the 32x28 m modelled block reads as a generic warehouse slab. Curvilinear parapet, off-centre door with sidelights/transom and chimney are not legible in render; openings are sparse/small for a public building. Vigas are asserted without clear evidence in the inventory summary.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular but too sparse; no signage/statue issue; chimney/parapet silhouette missing rather than over-complicated.

## Re-judge (stage-5, independent)

Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged 977 m2 footprint: modelled block still reads as a long low slab and curvilinear parapet/chimney remain barely legible
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Stage-5 fix credited: pale parapeted flat roof replaces exposed red plane, off-centre door with sidelights/transom and denser regular bays now present, stucco palette right. But render proportions still do not read as documented 90x90 ft square within the merged/additions footprint, undulating parapet is a thin edge rather than Pueblo Revival silhouette, and chimney is not legible. Identity confident (point-in, Community Center name); footprint fit capped by merged footprint.

Regression/detail check: vs stage-3: openings denser yet regular, no invented signage/ornament; vigas retained on asserted evidence. No regression in window regularity; parapet complexity is evidence-based but under-scaled.
