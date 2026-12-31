---
nrhp_ref: '79001446'
name: St. Paul's Methodist Protestant Church
state: nebraska
county: hitchcock
city: Culbertson
address: S of Culbertson on NE 17
gers_id: 2765b2b3-8709-483b-840e-a555bac58c77
overture_version: 1
status: held
held_reason: assumptive nearest <=25m, score 28 below 34, no road evidence
lon: -100.8155095
lat: 40.11440913
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001446
sculpt: sculpt.py
anchor:
  lon: -100.8155095
  lat: 40.11440913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a807797303459c075da649ea60e44402ebeb21c323459c099261186a60e44407b890c06323459c0ee02ca4ba30e4440b84bd180303459c05f76f464a30e44406a807797303459c075da649ea60e4440
  bbox:
  - -100.8155586
  - 40.1143584
  - -100.8154604
  - 40.1144598
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive nearest <=25m, score 28 below 34, no road evidence
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001446 — St. Paul's Methodist Protestant Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1900 stone church, faces south, gable-roofed rectangular speckled-rubble building; centered south entrance, double doors+two-pane transom, smooth lintel, low stone stoop; upper south gable imbricated shingles with oculus/plaque; brick stove chimney beside ridge; three double-hung sash windows each side wall; two rear windows slightly higher, rear upper weatherboarded. Photos 1-3 viewed (south/east, side, stone detail).

## Match decision

Chosen GERS `2765b2b3-8709-483b-840e-a555bac58c77` v1, score 28.0, dist 12.0 m,
area 86.6 m², sources OpenStreetMap. score 28.0, dist 12.0m, area 86.6m2, nearest by 53m over next candidate (65m); below 34 and no road-name evidence in match data, so assumptive nearest<=25m, identity_held. 8x11m rectangle fits small stone church in photos.
Anchor = footprint ring vertex-mean (-100.81550950, 40.11440913), never the NRHP point
(-100.81569883199995, 40.11445921600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 2.0°,
   model rect u -4.0..4.0, v -5.5..5.5 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Palette wall [0.72, 0.66, 0.55, 1], roof [0.62, 0.6, 0.56, 1], accent [0.25, 0.24, 0.22, 1], texture stone.
Heights eave 3.4 m / total 6.4 m. Eave 3.4m/total 6.4m from photo proportion vs 8m-wide facade; no Overture height.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 79001446 St. Paul's Methodist Protestant Church

Scores: 4/4/3.5/4/3 = 3.7
Verdict: PASS
Largest discrepancy: Identity is assumptive (score 28, no road evidence) and the imbricated-shingle upper gable is only a plain trim gable, so the plaque/oculus zone lacks its documented texture contrast.
footprintProblem: unsure-match

Independent judge (did not sculpt). Evidence: nomination Section 7/description and Photos 1-3 in cache-ne1-2; render of candidate.gltf via pipeline/render_gltf_png.py (wall texture not shown by that renderer, palette checked in sculpt.py/README).

Critique: Massing/roof 4 — small rectangular steep-gabled block, south entrance gable, proportions close to photo. Openings/bays 4 — centered south door, three sash windows per side, two higher rear windows and oculus all present and regularly spaced; double-door/transom detail is minimal. Features 3.5 — stoop, lintel band, oculus disc and offset brick stove chimney present; no lettering (acceptable) and shingle imbrication not differentiated. Materials/color 4 — speckled-rubble stone palette/texture and pale roof fit the black-and-white photos and text. Footprint fit 3 — 8x11 m rectangle, 86.6 m2, nearest candidate at 12 m with 53 m margin fits a small stone church, but score 28 is below the 34 bar with no road-name convergence, so identity remains held/unsure despite passing geometry.

Regression/detail check: Window rhythm is regular with no invented irregularity; silhouette correctly has no tower/spire/statue, chimney is beside the ridge as documented, no dormers or signage invented. No complexity without evidence seen.
