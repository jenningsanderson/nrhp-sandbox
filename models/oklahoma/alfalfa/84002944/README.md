---
nrhp_ref: '84002944'
name: Carmen IOOF Home
state: oklahoma
county: alfalfa
city: Carmen
address: N of Carmen
gers_id: fc970eb8-f954-48d3-897e-c09fe8932e1b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.46237831
lat: 36.59518812
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002944
sculpt: sculpt.py
anchor:
  lon: -98.46237831
  lat: 36.59518812
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000fc8804f8939d58c04514eef0324c4240019fc48c959d58c0698eacfc324c4240a8847181959d58c0c69ee2dd364c4240347568a2999d58c0de0ec3fd364c424058ef26ae999d58c04b47ef0a334c42407530ac2c9b9d58c0da01d715334c424099aa6a389b9d58c012b177352f4c4240e15f048d999d58c0c4b70b282f4c4240c318479b999d58c06793686e2a4c4240dcea8376989d58c002582e652a4c42408e08217b989d58c0381504ea284c4240eee87fb9969d58c0eb1b98dc284c4240716b77b4969d58c07fd5366a2a4c4240b9066cbd959d58c04419aa622a4c42400deebdae959d58c0d6f4ea2d2f4c424055a35703949d58c01dbb55212f4c4240fc8804f8939d58c04514eef0324c4240
  bbox:
  - -98.4625989
  - 36.594997
  - -98.4621563
  - 36.5954282
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002944 — Carmen IOOF Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Two-story flat-roof red-brick cruciform IOOF Home, nave/transept, Renaissance Revival rusticated buff quoins and window surrounds rectangular first floor round-arch second, six windows each story east/west nave, south nave entrance with white concrete portico four supports and stoop, transept south windows, stringcourse watertable, stucco roof cap, chimneys. Photos 1-2 viewed.

## Match decision

Chosen GERS `fc970eb8-f954-48d3-897e-c09fe8932e1b` v4, score 90.0, dist 0.0 m,
area 1195.6 m², sources Microsoft ML Buildings. score90 point-in-footprint 1196m2 cruciform outline; confident, footprint smaller than 170x175ft nomination extents, modelled to footprint.
Anchor = footprint ring vertex-mean (-98.46237831, 36.59518812), never the NRHP point
(-98.46238936799995, 36.59522601500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 8.2 m / total 9.0 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3.5/3.5/3.5/3 = 3.40; Verdict: HELD.
Largest discrepancy: footprint extents smaller than 170x175ft nomination; cruciform nave/transept compressed and quoins/surrounds thin.
Fix: Segmented alternating quoins at all cruciform corners, window surrounds as layered trim+glass rect/arch openings on nave, portico pediment gable and thicker columns, stringcourse/watertable bands thickened. Footprint-rooted scale kept (smaller than 170x175ft nomination extents) rather than inflating beyond footprint.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 84002944 Carmen IOOF Home
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint extents smaller than 170x175ft nomination; cruciform nave/transept compressed and quoins/surrounds thin.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Portico, round-arch upper windows, stringcourse/watertable and chimneys present; point-in-footprint identity confident. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimneys present; arched/rectangular window distinction regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: too-small footprint scale retained vs 170x175 ft nomination; quoins/surrounds/portico improved.
footprintProblem: too-small
