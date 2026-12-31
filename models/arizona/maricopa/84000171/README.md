---
nrhp_ref: '84000171'
name: Borden Milk Co. Creamery and Ice Factory
state: arizona
county: maricopa
city: Tempe
address: 1300-1360 E. Eigth St.
gers_id: 0fc5dd2d-dfa2-4e41-bbd5-64e554e48c0c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.91614055
lat: 33.4196231
eave_height_m: 6.8
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000171
sculpt: sculpt.py
anchor:
  lon: -111.91614055
  lat: 33.4196231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000c1e10511a9fa5bc0024466d3b6b54040deacc1fbaafa5bc032e2a716b6b54040d274d1ebaafa5bc01c7e37ddb2b5404068093202aafa5bc0d4b7cce9b2b540402015b5eaa9fa5bc077932930aeb5404010406a13a7fa5bc0cbbf9657aeb540400a3b7b1da7fa5bc03584be4fb0b54040c0fdca94a0fa5bc0ff5657aab0b5404007db3e9aa0fa5bc0db4c2abfb1b540402851e56a9afa5bc028a2ba14b2b540406a296a7a9afa5bc014596b28b5b54040ced1996a9cfa5bc07a66930db5b54040b68fcb6e9cfa5bc0d37d4adfb5b540404c44094499fa5bc0a327c00bb6b540407de882fa96fa5bc04f57772cb6b5404071f5ad2097fa5bc022307b7ebdb540408cc5cac39dfa5bc0dbdfd91ebdb54040a31ea2d19dfa5bc0c20765d0bfb540400c4d2377a2fa5bc05e961bb1bbb54040e8d2646ba2fa5bc0ca66b38fbab540402f3773a3a3fa5bc05ff8776cbab54040831ec594a3fa5bc0247035fcb8b54040c3633f8ba5fa5bc09c8c2ac3b8b54040b72b4f7ba5fa5bc019106b3bb7b54040c1e10511a9fa5bc0024466d3b6b54040
  bbox:
  - -111.916686
  - 33.4193783
  - -111.915465
  - 33.4199162
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000171 — Borden Milk Co. Creamery and Ice Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS Text+Photos both not digitized; substitute cited inference flagged: City of Tempe/Wikipedia summary - Mission/Spanish Revival red-brick creamery/ice factory compound nine buildings, 1927 Borden remodel curvilinear parapet walls, 1915 Commercial Box prism-block office, glass clerestory to 35ft steel suspension wooden ceilings, brick/concrete/block/frame/metal variety. Modelled as main compound massing only within merged footprint; individual nine buildings not separable in footprint.

## Match decision

Chosen GERS `0fc5dd2d-dfa2-4e41-bbd5-64e554e48c0c` v2, score 29.8, dist 10.2 m,
area 3538.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest <=25m assumptive score29.8 dist10.2 area3539 merged complex footprint; modelled compound shrunk within footprint, identity_held, complex flagged.
Anchor = footprint ring vertex-mean (-111.91614055, 33.41962310), never the NRHP point
(-111.91578296399996, 33.41940146700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -51.1..63.2,
   v -27.5..32.8 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: compound differentiated into separable ranges — main brick block + clerestory, east flat-roof brick range, east gabled block/frame range, 1915 prism-block office (pale trim block, storefronts, parapet), north frame gabled range, north brick metal-shed range, NW ice range with loading doors; curvilinear Mission parapet as sine profile. Range layout/material assignment INFERRED from cited substitute summary (NPS Text/Photos not digitized), flagged; identity cap unchanged.

Palette WALL [0.56, 0.32, 0.24, 1] / ROOF [0.5, 0.42, 0.36, 1] / ACCENT dark glass [0.15, 0.17, 0.19, 1], TEXTURE brick,
from documented materials above. Heights eave 6.8 m / total 10.7 m:
Eave 6.8/total 10.7m: clerestory cited to 35ft (10.7m) = total. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000171 Borden Milk Co. Creamery and Ice Factory

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: inferred nine-building creamery/ice-factory compound collapsed into a generic main block with clerestory monitor and flat wings; NPS Text and Photos both not digitized, substitute inference only
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Red-brick main block, raised glass clerestory to the cited 35 ft, curvilinear Mission parapet steps, east/west/north wings and industrial stack give an industrial compound impression, but the 1915 prism-block office, individual nine buildings and material variety are not separable in the 3539 m2 merged footprint. Assumptive/complex/inferred identity caps footprint at 2.

## Regression / detail check
Regression/detail: clerestory and parapet-step rhythm regular, stack seated; complexity is invented compound massing, labelled inferred in README, not evidence-based detail.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: inferred nine-building compound layout within merged footprint; NPS Text/Photos both not digitized, substitute inference only
footprintProblem: complex
Critique: Compound now differentiated into separable ranges (main brick + clerestory, east flat/gabled ranges, pale prism-block office with storefronts/parapet, north frame and brick/metal ranges, NW ice range with loading doors, sine-profile Mission parapet), but range layout/material assignment is inferred from cited substitute summary and clerestory reads flat in renders. Merged/complex identity caps footprint at 2.
Regression/detail check: vs stage-3: differentiation is labelled inference, not evidence; opening rhythm regular, no silhouette invention beyond flagged compound massing.
