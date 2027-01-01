---
nrhp_ref: '77000540'
name: "Severson, Nels, Barn"
state: iowa
county: Mitchell
city: Carpenter
address: "N of Carpenter"
gers_id: 78ef24d2-ad12-45aa-aa66-caa104171d9d
status: held
held_reason: "Quality above bar (mean 3.60) but footprint fit 2.5 <3: sole candidate at 12.5 m, identity not independently confirmed (footprint_problem unsure-match), held/publishable false pending identity verification."
footprint_problem: unsure-match
lon: -93.01097444999999
lat: 43.42244755
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000540
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 4.0, materials_color: 4.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: "Quality above bar (mean 3.60) but footprint fit 2.5 <3: sole candidate at 12.5 m, identity not independently confirmed (footprint_problem unsure-match), held/publishable false pending identity verification."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.01097444999999
  lat: 43.42244755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000939a2ca4b24057c0c0cc77f013b64540afaa03c5b44057c00d22084614b6454026512ff8b44057c0bbb9539511b645400a4158d7b24057c06e64c33f11b64540939a2ca4b24057c0c0cc77f013b64540
  bbox:
  - -93.0110455
  - 43.4224014
  - -93.0109034
  - 43.4224937
publishable: false
---

# 77000540 - Severson, Nels, Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

1867 two-story irregularly-cut local limestone barn 30x32 ft, 18-inch walls in lime mortar, gable roof (wood shingles replaced by cedar shakes), projecting rafter ends, hewn-timber lintels over door/larger openings, rectangular tie-rod plates at irregular heights below eaves; west double-door animal entrance with hay-loft opening above, long sides with small almost-square wood-framed ventilation openings, east door and two very small openings, south loft opening and several small square openings. Photo viewed (gable end + long side).

Footprint: Overture 2026-12-16.0 GERS `78ef24d2-ad12-45aa-aa66-caa104171d9d` v4,
97.0 m2, match score 27.5, distance 12.5 m.
Anchor is the footprint ring vertex-mean (-93.01097444999999, 43.42244755),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: true.

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge and identity verification: sole candidate 97.0 m2 at 12.5 m (score 27.5, assumptive nearest) matches documented 30x32 ft size, but identity not independently confirmed, so footprint_problem unsure-match. No quality scores are
claimed by the sculptor.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 4.0, openings/bays 3.5, features 4.0, materials/color 4.0, footprint fit 2.5; mean 3.60. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: unsure-match. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): two-storey limestone barn, brown shake gable roof, small almost-square ventilation openings at documented irregular heights, tie-rod plates under eaves, and gable-end door now clean dark panel (fragmented pale panel fixed). Massing/palette/openings match documented 30x32 ft, as does the 97.0 m2 candidate. Held only on footprint fit 2.5, footprint_problem unsure-match: assumptive nearest at 12.5 m (score 27.5), identity unconfirmed. Regression/detail: irregular openings are evidence-based, not a regression. Fix: verify identity (imagery/site).
