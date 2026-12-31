---
nrhp_ref: '83002325'
name: Daniels, O. J., House
state: idaho
county: jerome
city: Jerome
address: S of Jerome
gers_id: 69870588-a3b9-41f8-ac6b-ee65e4a2b330
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5188195
lat: 42.654672500000004
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002325
sculpt: sculpt.py
anchor:
  lon: -114.5188195
  lat: 42.654672500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002060adda35a15cc00f0a4ad1ca5345405723bbd232a15cc00f0a4ad1ca5345405723bbd232a15cc0200da7cccd5345402060adda35a15cc0200da7cccd5345402060adda35a15cc00f0a4ad1ca534540
  bbox:
  - -114.518912
  - 42.654627
  - -114.518727
  - 42.654718
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002325 — Daniels, O. J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story house approx 29x33 ft, shallow gable roof, white horizontal clapboards in gables above one-story rubble walls, 1/1 double-hung sash with flat stone arches, centered door on gable front flanked by two windows, three symmetrically spaced windows on each side wall, concrete stoop, frame addition approx 26x12 ft across rear with slightly lower gable roof. Photo: view from northeast, gable front with door/window/window, side three windows, chimney.

## Match decision

Assumptive: nearest footprint 25.8 m from NRHP point, 15.2x10.1 m / 152 m2, converging with documented house+rear addition plan; no other candidate within 348 m. Identity flagged unsure-match. Chosen 69870588-a3b9-41f8-ac6b-ee65e4a2b330 v4 score 14.2, dist 25.8 m,
area 152.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5188195, 42.6546725), never the NRHP point
(-114.51868636899997, 42.65439520900003).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.0 m / total 5.0 m from documented dimensions
and photo proportion. Wall [0.34, 0.29, 0.24, 1], roof [0.38, 0.35, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Front orientation (east) inferred from photo view direction; addition fenestration plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002325

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity rests on an assumptive nearest footprint 25.8 m from the NRHP point (score 14.2), so placement/identity is unproven and footprint fit is capped; the prominent brick chimney in the northeast photo is reduced to a flat ridge cap.
footprintProblem: unsure-match

Shallow gable, centred gable-front door, three side windows and lower rear frame addition follow Section 7; white clapboard gables are not distinct from stone walls and flat stone window arches are absent.

Fix round: none applied — cap is identity-based (unsure-match, assumptive nearest footprint 25.8 m away); model left unchanged per identity-cap rule, no stage-5.
