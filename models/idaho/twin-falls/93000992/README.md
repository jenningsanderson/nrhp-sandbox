---
nrhp_ref: '93000992'
name: Morse, Burton, House
state: idaho
county: twin-falls
city: Twin Falls
address: 136 Tenth Ave. N.
gers_id: f0f21b9e-cfb8-4cbf-970b-0791648c29a0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.46214485
lat: 42.5626151
eave_height_m: 3.9
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000992
sculpt: sculpt.py
anchor:
  lon: -114.46214485
  lat: 42.5626151
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009ecebaeb919d5cc06f4d15e7034845403dc04989939d5cc0bb82c87d06484540489341a4959d5cc0ec6ef9a303484540a8a1b206949d5cc0a039460d014845409ecebaeb919d5cc06f4d15e703484540
  bbox:
  - -114.4622584
  - 42.5625321
  - -114.4620313
  - 42.5626981
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000992 — Morse, Burton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1908 Colonial Revival 1.5-story weatherboard house, gabled front (NE) with flared cornice returns, central classical portico on paired square columns on brick piers, plain entablature flat roof, three brick steps, four-panel door with pilasters, flanking three-sided flat-roof bays each four 4/4 sash, attic arched 4/1 window with keystone, east five grouped sash + square bay four grouped sash, slender rear chimney, north flared exterior chimney + two 1/1 rear, rear door/paired+triple sash, asphalt roof, stucco foundation. Photos NE/east/west.

## Match decision

score 90 point-in-footprint, 169.8m2; rotated square outline 14.4x12.0m in frame, house inset, garage (contributing, rear) not in outline/not modelled.
Candidate f0f21b9e-cfb8-4cbf-970b-0791648c29a0 v1 score 90.0, dist 0.0m, area 169.8m2, height None, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-114.46214485, 42.5626151), never the NRHP point [-114.46215289899999, 42.56256752300004].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 42.4deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 3.9 m / total 7.2 m from nomination stories/dimensions and photo proportion.
Wall [0.88, 0.85, 0.78, 1], roof [0.34, 0.3, 0.27, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Garage not modelled (outside matched footprint); muntin counts simplified to plain sash. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Portico restored with paired square columns on brick piers, plain entablature, brick steps and four-panel door; each front three-sided bay carries four 4/4 sash on three faces; east square bay projects with four grouped sash separated from the five grouped sash; brick chimneys at documented size with north exterior flare; roof pitch/eave reduced to photo proportion with flared cornice returns.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: roof pitch reduced (ridge 6.15m) and eaves narrowed (overhang 0.18m); portico door plain light four-panel (no window grid) between widened paired columns on brick piers; bay sash plain 1x1 bars; white baseColorFactor over light weatherboard texture, plain sash accent.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 93000992 — Morse, Burton, House — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/2.5/2.5/3.0/3.5 = 2.9
Verdict: HELD
Largest discrepancy: East grouped sash and square bay collapse into continuous grid bands and the portico/bays lose their four-sash composition.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Gabled-front 1.5-story weatherboard form, central portico position, flanking bays and attic arched window are present. Roof pitch/eaves are too steep and deep, flared cornice returns absent, paired square portico columns on brick piers merge into the door block, each three-sided bay shows one square window instead of four 4/4 sash, east five grouped sash plus square bay are grid bands with no projecting bay, and both chimneys are oversized cream slabs instead of brick (north flared exterior chimney especially).

## Fix instructions (next round)

- Restore portico: paired square columns on brick piers, plain entablature, steps, four-panel door.
- Four 4/4 sash per front bay on three faces; project east square bay and separate five grouped sash.
- Brick chimneys at documented size/flare; reduce roof pitch/eave to photo proportion with cornice returns.

Final scores: 3/3.5/3/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Roof remains too steep with deep eaves and the portico door reads as a window grid between merged columns.
footprintProblem: none
Final scores: 3/3.5/3/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Roof remains too steep and deep, compressing the front gable and portico, and the plain door reads as a grey louvered panel between weak paired columns.
footprintProblem: none
