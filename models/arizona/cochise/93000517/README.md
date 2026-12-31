---
nrhp_ref: '93000517'
name: Portal Ranger Station
state: arizona
county: cochise
city: Portal
address: Forest Rd. 42A SW of Portal, Coronado NF
gers_id: c03fbb58-3a65-4117-ae6c-daf92b724588
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.16229302
lat: 31.89883928
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000517
sculpt: sculpt.py
anchor:
  lon: -109.16229302
  lat: 31.89883928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005635f746634a5bc0ded4f6651fe63f40c718b380644a5bc064cbf27519e63f40c8d9cfbd624a5bc037e3344415e63f408d96a883614a5bc0876d8b321be63f405635f746634a5bc0ded4f6651fe63f40
  bbox:
  - -109.1623842
  - 31.898762
  - -109.1622018
  - 31.8989166
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000517 — Portal Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1934-35 Portal office (standard plan B-3): rectangular wood with riverbed rock veneer, concrete foundation, medium gable asphalt tile, brackets, decorative half-timbers in gable, open porch SE gabled roof on half-concrete/half-rock pillars, two panelled doors 6 panes, 6/1 sash concrete sills/headers (Section 7 + photo). Complex, modelled office/visitor-center building only.

## Match decision

Chosen GERS `c03fbb58-3a65-4117-ae6c-daf92b724588` v1, score 16.2, dist 23.8 m,
area 151.8 m², sources OpenStreetMap, name Cave Creek Visitor Information Center.
nearest 151.8m2 at 23.8m named 'Cave Creek Visitor Information Center' = office in later use; assumptive. Identity: identity_held: assumptive, complex office only.
Anchor = footprint ring vertex-mean (-109.16229302, 31.89883928), never the NRHP point
([-109.16204602899995, 31.899021110000035]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.3×12.4 m block on footprint axes
   (u at -125.2°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.58, 0.52, 0.46, 1], roof [0.38, 0.34, 0.3, 1], accent [0.35, 0.25, 0.18, 1],
   texture stone.
5. Fix round (stage-5, = candidate): floating sign-like half-timber panel removed; half-timbers moved to both gable-end walls; riverbed-rock veneer wainscot + concrete foundation; half-rock/half-timber porch pillars with caps; rear brackets. Office only of complex. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 3.4 m / total 5.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 93000517 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: riverbed-rock veneer, half-timbered gable and half-rock porch pillars are not represented; complex office only
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Medium gable and gabled open porch are present and the visitor-centre name supports the office identification. Walls read as plain stucco/stone colour, brackets/half-timbers and two-door/6/1 sash detail are weak, and a brown roof panel reads as an unexplained sign-like slab.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular; porch silhouette plausible, unexplained roof panel should be removed or evidenced.

## Re-judge (stage-5, independent)

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: complex office only on assumptive footprint (23.8 m); half-timbered gable detail not legible in render
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Floating sign-like panel removed; riverbed-rock veneer wainscot, concrete foundation, half-rock/half-timber porch pillars with caps and rear brackets added; medium gable and gabled porch match Section 7/photo, visitor-centre name supports office ID. Two-door/6-1 sash and half-timbers remain weak; below bar.

Regression/detail check: vs stage-3: unexplained roof panel gone (detail regression fixed), openings regular, porch silhouette improved, no invented signage.
