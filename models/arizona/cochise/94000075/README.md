---
nrhp_ref: '94000075'
name: Treu, Max, Territorial Meat Company
state: arizona
county: cochise
city: Benson
address: 305 E. 4th St.
gers_id: c16cb1ff-9764-4b91-baaf-05836ae41e96
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.29517125
lat: 31.96766747
eave_height_m: 5.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000075
sculpt: sculpt.py
anchor:
  lon: -110.29517125
  lat: 31.96766747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000005a3c0675db925bc0e461461dc2f73f40f295404aec925bc096f551fccef73f4010087426ed925bc0fddd9623bff73f40994ddb1aec925bc0631f09a0bdf73f4004183b86ec925bc07946b64eb7f73f40c4ec65dbe9925bc0d9caf044b5f73f40e2a9ec60e9925bc011b11c7cbcf73f4089daecfee7925bc0b238526cbbf73f401eb1cc11e8925bc006c71b4fbaf73f403c9f01f5e6925bc006b3ae76b9f73f404e380543e7925bc015fd46e0b4f73f404f8358ece5925bc0b07f8ddab3f73f40c68844a1e5925bc0134dfb41b8f73f403830b951e4925bc02b4d4a41b7f73f409db3aacae3925bc09ed55d34bff73f402dd0ee90e2925bc057cd7344bef73f4074f27dcce2925bc0950b3ac6baf73f401064f327e0925bc0720d7dc1b8f73f402e7d9ef5df925bc02f127fb9bbf73f40b87deab3de925bc0410ddfc2baf73f40a68526e4de925bc0ef7618eeb7f73f404d2954dcdd925bc067dbc424b7f73f40d0639467de925bc0eef19df3aef73f400c0cb496dd925bc077c13b54aef73f40e8bf07afdd925bc04e76d8e9acf73f405303cde7dc925bc07e422c51acf73f405a3c0675db925bc0e461461dc2f73f40
  bbox:
  - -110.2957245
  - 31.9674731
  - -110.2946446
  - 31.9680021
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000075 — Treu, Max, Territorial Meat Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

Max Treu Territorial Meat Co: rectangular double-brick strip store, symmetrical brick/stucco facade, stepped parapet above neighbours, central 1-light door transom, storefront windows, clerestory row of three 6-light fixed windows, sign above clerestory, slightly pitched composition roof (Section 7; Photos PDF not digitized, text-only). Modelled storefront block offset east within merged strip footprint toward NRHP point.

## Match decision

Chosen GERS `c16cb1ff-9764-4b91-baaf-05836ae41e96` v1, score 30.4, dist 9.6 m,
area 2768.8 m², sources OpenStreetMap, name None.
nearest 2768.8m2 at 9.6m = whole commercial strip merged; identity in strip by point, modelled offset block, merged flag. Identity: identity_held: merged strip, text-only.
Anchor = footprint ring vertex-mean (-110.29517125, 31.96766747), never the NRHP point
([-110.294743988, 31.96791395300005]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11×24 m block on footprint axes
   (u at 167.4°, front at +v), roof form per evidence (flat).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.55, 0.32, 0.24, 1], roof [0.45, 0.42, 0.4, 1], accent [0.25, 0.22, 0.2, 1],
   texture brick.
5. Fix round (stage-5, = candidate): three-tier stepped parapet rising above neighbours (total height now 6.9 m); larger symmetrical storefront windows, door transom, stucco upper facade, sign panel above clerestory; invented side openings removed (blank party walls). Identity within merged strip remains unverified. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 5.2 m / total 6.0 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000075 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: whole 2768.8 m2 commercial strip is merged; modelled storefront block offset within it is unverified and parapet is flat, not stepped above neighbours
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Text-only evidence is followed in code: symmetrical storefront, central door, clerestory row of three windows and sign panel. Render shows a long blank side and the facade detail is not legible; brick/stucco facade distinction is texture-dependent. Identity-in-strip needs verification.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Clerestory/storefront rhythm regular in code; sign panel blank appropriately, stepped-parapet silhouette missing.

## Re-judge (stage-5, independent)

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: whole 2768.8 m2 commercial strip merged; modelled block position within strip unverified, evidence text-only
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Three-tier stepped parapet, larger symmetrical storefront, door transom, stucco upper facade, sign panel above clerestory row of three, and blank party walls (invented side openings removed) follow Section 7. Stepped parapet barely legible from render angle and identity-in-strip needs verification; footprint fit remains low.

Regression/detail check: vs stage-3: clerestory/storefront rhythm regular, blank sign appropriate, side-opening regression removed. No new complexity without evidence.
