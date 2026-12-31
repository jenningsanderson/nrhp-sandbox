---
nrhp_ref: '96000759'
name: Kinjockity Ranch
state: arizona
county: cochise
city: Hereford
address: 10047 E. AZ 92
gers_id: 9d671436-6304-4a92-ae18-e3648b5a2784
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.22157192
lat: 31.38699001
eave_height_m: 4.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000759
sculpt: sculpt.py
anchor:
  lon: -110.22157192
  lat: 31.38699001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000473a03232f8e5bc02926ca390c633f404e8a45c22d8e5bc00c0d1f6c0c633f40365f80d82d8e5bc0d8840f8013633f40431372ef2b8e5bc0ae6186c613633f405b6c49fd2b8e5bc00b2a053818633f40897148b42e8e5bc0475c5bd317633f40711871a62e8e5bc014138a6313633f402f0f3e392f8e5bc0f69dba4d13633f40cad303302f8e5bc0b616c15a10633f400cdd369d2e8e5bc0d48b907010633f4059bf99982e8e5bc087c66efa0e633f4017b6662b2f8e5bc069519fe40e633f40473a03232f8e5bc02926ca390c633f40
  bbox:
  - -110.2216323
  - 31.3869053
  - -110.2214316
  - 31.3870883
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000759 — Kinjockity Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1939-40 Kinjockity main house: Pueblo Revival stuccoed adobe, flat built-up roof irregular stepped parapet, second-storey mass, entry patio/portal ocotillo ribs + peeled logs stucco fascia, carved painted vertical-board door, casement windows, vigas, second covered patio, living-room wing (Section 7 + photo). Ranch complex 5 buildings, modelled main house only.

## Match decision

Chosen GERS `9d671436-6304-4a92-ae18-e3648b5a2784` v1, score 16.1, dist 23.9 m,
area 205.6 m², sources Google Open Buildings, name None.
nearest 205.6m2 at 23.9m score 16.1 assumptive as main house; complex partial. Identity: identity_held: assumptive main house, complex partial.
Anchor = footprint ring vertex-mean (-110.22157192, 31.38699001), never the NRHP point
([-110.22130662799998, 31.386833284000033]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×14 m block on footprint axes
   (u at 2.4°, front at +v), roof form per evidence (flat).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.87, 0.8, 0.68, 1], roof [0.62, 0.36, 0.26, 1], accent [0.32, 0.22, 0.16, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): irregular stepped parapet over pale built-up roof; entry portal and second covered patio as thick stucco slabs with peeled-log fascia, posts and ocotillo-rib screens; casements on second-storey front wall. Main house only, assumptive identity remains. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 4.4 m / total 6.2 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 96000759 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: ranch complex modelled as assumptive main house only; entry portal/patio with ocotillo ribs, peeled-log fascia and second covered patio are not legible
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Stucco flat-roof mass with second-storey block and vigas gestures at the Pueblo Revival main house. Irregular stepped parapet, carved door, casements and living-room wing do not read; exposed red roof planes dominate. Identity as main house is assumptive.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings sparse/regular; parapet/portal silhouette missing rather than over-complicated, no signage invented.

## Re-judge (stage-5, independent)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: ranch complex modelled as assumptive main house only (23.9 m); entry portal/patios barely legible in render
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Irregular stepped parapet over pale built-up roof replaces red planes; entry portal and second covered patio as stucco slabs with peeled-log fascia/posts/ocotillo screens and second-storey casements added per Section 7/photo. Second-storey mass and carved door/casement detail still weak, main-house identity assumptive, complex partial.

Regression/detail check: vs stage-3: parapet/portal silhouette improved, openings regular, vigas/ocotillo evidence-based, no signage invented. No regression.
