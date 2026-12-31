---
nrhp_ref: '100000455'
name: Executive Towers
state: arizona
county: maricopa
city: Phoenix
address: 207 W. Clarendon
gers_id: 89f86b97-953d-4550-91b0-b8c12a05337c
overture_version: 2
status: finished
held_reason: null
lon: -112.07691846
lat: 33.49113978
eave_height_m: 66.0
total_height_m: 66.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000455
sculpt: sculpt.py
anchor:
  lon: -112.07691846
  lat: 33.49113978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000a7806a72e7045cc042846ee5dbbe4040cbe31f6ce7045cc05e5d5f35e0be40407d5a457fe8045cc0461b9139e0be4040e89a6e7ee8045cc040ceead3e0be404022d85d45eb045cc0ce88d2dee0be4040b7973446eb045cc0c3c6ab62e0be404046668929ec045cc0ab84dd66e0be4040a4de5339ed045cc093420f6be0be40403fce8f1aee045cc0e6406a6ee0be4040746e241aee045cc0c883e3e8e0be4040c0e8f2e6f0045cc0573ecbf3e0be404055a8c9e7f0045cc0343ad67be0be4040d83e2ebbf1045cc01cf80780e0be4040a8ba91c3f1045cc0ba8cf6d3dabe4040200835e8f0045cc0668e9bd0dabe4040b4c70be9f0045cc09688015cdabe404057105e16ee045cc0730e4350dabe4040c2508715ee045cc05a56abc0dabe4040c9d4134ceb045cc037dcecb4dabe404094347f4ceb045cc0498f954edabe4040e2676d64e8045cc02515d742dabe404018080264e8045cc0e9e280a7dabe4040d1ff1774e7045cc001254fa3dabe4040a7806a72e7045cc042846ee5dbbe4040
  bbox:
  - -112.0772561
  - 33.4910358
  - -112.0766249
  - 33.49124
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 100000455 — Executive Towers

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1963 22-story Modernist/Miesian residential tower, narrow rectangular form, cantilevered balconies projecting from four elevations each story (south deeper), structural piers/solid vertical panels, glass balcony doors, north primary facade with porte-cochere, reflecting pool, podium, circular mosaic-tile projection, south recessed open staircase/fire escape, concrete/ceramic/glass. Text+figures read.

## Match decision

Chosen GERS `89f86b97-953d-4550-91b0-b8c12a05337c` v2, score 90.0, dist 0.0 m,
area 1214.0 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 53.9.
score90 point-in area1214m2 bbox58.6x22.6 tower+podium; Overture height35.5 rejected vs documented 22 stories (~66m).
Anchor = footprint ring vertex-mean (-112.07691846, 33.49113978), never the NRHP point
(-112.07689999999997, 33.491190000000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.84, 0.82, 0.78] / roof [0.74, 0.72, 0.68] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 66.0 m / total 66.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 100000455 Executive Towers (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read with figures; Photos PDF placeholder, text/figures-only judgement. Identity confident: point-in footprint.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: The podium range has walls but no roof cap, leaving a roofless podium ring around the tower; balconies are continuous slabs on all four elevations rather than individual cantilevered balconies
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Narrow 22-story rectangular tower at 66 m, structural pier strips, per-floor balcony slabs, regular glass-door bays on long elevations, north porte-cochere slab on columns, circular mosaic projection cylinder and south staircase strip match the Modernist description and the point-in footprint/podium bbox. Pale concrete palette with stucco TEXTURE (renderer-ignored), pale flat roof and dark glass are correct.

## Regression + detail check

Regression/detail: balconies, porte-cochere and mosaic projection are evidenced defining features; openings regular/on-plane (top-floor heads just reach the eave). No unevidenced features. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
