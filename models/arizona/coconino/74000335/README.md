---
nrhp_ref: '74000335'
name: Hermits Rest Concession Building
state: arizona
county: coconino
city: Grand Canyon
address: Grand Canyon National Park
gers_id: b277e011-0c15-43aa-8fff-528bd480d657
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.21111101
lat: 36.06205117
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000335
sculpt: sculpt.py
anchor:
  lon: -112.21111101
  lat: 36.06205117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000058e36c3a820d5cc0f70489edee074240539f9a81800d5cc00dc51d6ff2074240dbf236db810d5cc0300b92e3f3074240101a660d830d5cc054fb1983f3074240e04d12a6830d5cc019fd0d7ff20742404bd356db830d5cc0c588e9e7f207424045550218850d5cc04fbae303f10742401c52561d830d5cc021b88086ed07424058e36c3a820d5cc0f70489edee074240
  bbox:
  - -112.2112484
  - 36.0619362
  - -112.2109684
  - 36.0621304
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000335 — Hermits Rest Concession Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Hermits Rest: native stone and log rustic structure on canyon rim, enclosed sales room with porch/veranda extending toward rim on log posts, porch roof of limbs/timber with mud mortar, gigantic recessed stone fireplace whose back wall curves in half-dome. Text+photo viewed.

## Match decision

Chosen GERS `b277e011-0c15-43aa-8fff-528bd480d657` v2, score 13.3, dist 113.8 m,
area 283.8 m², name 'Hermit’s Rest', sources ['OpenStreetMap'],
evidence ["name-sim 0.53 'Hermit’s Rest'"]. identity by exact name convergence despite 113.8m point offset; identity_held.
Anchor = footprint ring vertex-mean (-112.21111101, 36.06205117), never the NRHP point [-112.21184479099998, 36.06108805000008].
Modelled rect 15.3×15.7 m on footprint PCA axes (u at 75.4°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 4, sides 3, floors [(0.9, 2.6)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.58, 0.5, 0.42, 1] / roof [0.4, 0.32, 0.24, 1] / accent [0.3, 0.22, 0.16, 1], texture stone — from documented materials, not generic tan.
Heights eave 3.6 m / total 5.6 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

porch attached within wall width on log posts (was floating beyond east wall); half-dome fireplace enlarged, protruding from front wall with arched opening, cone cap; duplicate door removed; windows dark. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 74000335 Hermits Rest Concession Building (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: gigantic recessed stone fireplace/half-dome barely legible (small buried dome) and porch/veranda roof planes float detached
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Exact-name footprint convergence despite 113.8m NRHP point offset, identity_held. Stone/log palette is documented, but enclosed sales room + rim porch on log posts, limb/timber porch roof and curved half-dome fireplace back do not read in render; openings sparse generic.

## Regression / detail check
Detached flat porch-roof planes on thin posts; roof planes overlap/gap; no unevidenced chimney/dormer/signage; window regularity sparse but plausible.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: gigantic recessed stone fireplace half-dome reads as umbrella-like porch dome; openings sparse/generic, identity_held by exact name despite 113.8m point offset
footprintProblem: none

### Critique
Stage-5 attached porch within wall width on log posts, enlarged half-dome fireplace protruding with arched opening and cone cap (legible opposite view), removed duplicate door. Stone/log palette documented. Enclosed sales room, limb/timber porch roof and curved fireplace back still do not read as documented; windows few X shards.

### Regression / detail check
Floating porch planes fixed vs stage-3; no new detached elements. Bay rhythm sparse; no invented dormer/signage; dome silhouette improved but form ambiguous.
