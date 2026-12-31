---
nrhp_ref: '94000073'
name: Martinez, W. D., General Merchadise Store
state: arizona
county: cochise
city: Benson
address: 180 San Pedro St.
gers_id: 645427b7-be06-496a-9a53-5c513fe037f6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.29559139
lat: 31.96738865
eave_height_m: 4.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000073
sculpt: sculpt.py
anchor:
  lon: -110.29559139
  lat: 31.96738865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000075fe92f9ec925bc04d56fb2aaff73f4051227832ee925bc0036cf6f69df73f404033880fec925bc06f5633219cf73f40e78efe97eb925bc024021fcda2f73f40acec16dcea925bc0a1c7de41a2f73f40171637c9ea925bc0a09394aaa3f73f4047e28a30ea925bc0e8cfc831a3f73f40b827a325ea925bc0a09394aaa3f73f4088ebbd9de9925bc0b2463d44a3f73f400624ab6ce9925bc0ed6c23f9a5f73f402928a0e4e9925bc0dbb97a5fa6f73f40f414de8ae9925bc084ebf6feabf73f40296dbb1aea925bc00d2b2680acf73f400bf8eb04ea925bc0488556ccadf73f40f2391c02ec925bc0a6b5696caff73f40464f8017ec925bc0cbbf9657aef73f4075fe92f9ec925bc04d56fb2aaff73f40
  bbox:
  - -110.2957884
  - 31.9672261
  - -110.2954971
  - 31.9675205
publishable: false
footprint_problem: merged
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

# 94000073 — Martinez, W. D., General Merchadise Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1921 Martinez store: 1-story rectangular ~1688+100 sq ft, poured concrete stucco walls, corrugated metal gable roof, stepped parapet on San Pedro facade, chamfered corner entry SE with 10ft double carved doors, large 4-light storefront windows, 2/2 DH, wrap-around porch corrugated roof 4x4 posts, rear office addition shed roof (Section 7 + photo).

## Match decision

Chosen GERS `645427b7-be06-496a-9a53-5c513fe037f6` v1, score 29.2, dist 10.8 m,
area 548.0 m², sources OpenStreetMap, name None.
nearest 548m2 at 10.8m merged/oversize vs documented ~166m2; modelled documented-size block at footprint anchor, merged flag. Identity: identity_held: merged footprint.
Anchor = footprint ring vertex-mean (-110.29559139, 31.96738865), never the NRHP point
([-110.29538308499997, 31.96737620600004]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×12 m block on footprint axes
   (u at -103.6°, front at +v), roof form per evidence (gable_v).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.92, 0.9, 0.84, 1], roof [0.55, 0.56, 0.58, 1], accent [0.25, 0.22, 0.2, 1],
   texture stucco.
5. Fix round (stage-5, = candidate): block shrunk to documented ~166 m2 (15x11 m) in merged footprint; chamfered corner prism with 10 ft double doors on chamfer wall; large 4-light storefront windows; steeper corrugated gable behind taller stepped San Pedro parapet; wrap-around porch on front and side. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 4.0 m / total 5.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000073 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged 548 m2 footprint and roof reads as a hip/pyramid rather than corrugated gable behind a stepped San Pedro parapet; chamfered corner entry and large storefront windows missing
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Wrap-around porch on posts, corrugated-metal roof colour and stucco walls are present, and stepped parapet is attempted in code. In render the storefront identity is lost: no legible 10 ft double doors, 4-light windows or chamfered SE corner. Modelled block is documented-size within a merged footprint.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings too sparse for a store; parapet/porch silhouette weak, no signage invented.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged 548 m2 footprint vs documented ~166 m2; gable still reads low/hip-like behind parapet in render
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Documented-size 15x11 m block, chamfered corner prism with 10 ft double doors, large 4-light storefront windows, steeper corrugated gable behind taller stepped San Pedro parapet and wrap-around porch now present. Storefront identity much clearer; merged footprint/placement unverified caps fit.

Regression/detail check: vs stage-3: openings larger and regular for a store, porch/parapet silhouette improved, no signage invented. No regression.
