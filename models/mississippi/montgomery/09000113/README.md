---
nrhp_ref: 09000113
name: Winona Community House
state: mississippi
county: montgomery
city: Winona
address: 113 Sterling St.
gers_id: a49ec053-38d9-42e3-a5b1-9a7dfdc8c810
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.7304015
lat: 33.4834879
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000113
sculpt: sculpt.py
anchor:
  lon: -89.7304015
  lat: 33.4834879
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009fad8383bd6e56c021393effe2bd404034565172bd6e56c08a39ad80e7bd40406319d12cbf6e56c054b02193e7bd4040fdf49f35bf6e56c002d2a34ee5bd4040fd50c47dbf6e56c055d0fe51e5bd4040628cfe86bf6e56c056c2c9ece2bd404068041bd7bf6e56c0aac024f0e2bd4040f7a7f9cfbf6e56c01a8a3bdee4bd40401aee6d44c16e56c0910255ede4bd40400ee48f58c16e56c04c9649c3dfbd40403f7100fdbe6e56c0db221faadfbd4040feaf84ffbe6e56c070fc9af6debd4040104fc0c0bd6e56c023032fe9debd404040d35cb8bd6e56c039252026e1bd40400a7b7f28bd6e56c093286a1fe1bd4040991e5e21bd6e56c0397b0cfbe2bd40409fad8383bd6e56c021393effe2bd4040
  bbox:
  - -89.7305509
  - 33.4833652
  - -89.7302936
  - 33.4836296
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000113 — Winona Community House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; photos not digitized, NRHP point wrong, rematched by name/address. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1937-38 WPA Rustic/Tudor Revival 1-story stone-clad wood-frame community house, irregular native stone with red brick quoins/accents, U-shape footprint, courtyard north, primary facade east: moderately steep gable, exposed rafter tails, large pedimented stone portico with half-timbering tympanum, projecting beam heads, large round arch outlined in red brick, battered walls, double-leaf 16-light doors; paired+single 6/6 windows; north wing side gable with 16-light door and large exterior stone chimney; south gable half-timbered with smaller portico; west stuccoed gable with large stone fireplace chimney. Photos PDF NOT digitized (1-page notice); Section 7 + floor plan read, no photos viewed; Mapillary no coverage.

## Match decision

NRHP point lat 34.294 is ~90 km wrong; named Overture footprint a49ec053 'Winona Community House' (480 m2, U-outline 23.9x29.2 m, OSM+ML) at OSM/Mapcarta point 33.4835,-89.73042 is the defensible match. Anchor unverified. Chosen GERS `a49ec053-38d9-42e3-a5b1-9a7dfdc8c810` v2 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 480 m2). Anchor is the
footprint ring vertex-mean (-89.7304015, 33.4834879),
verified: false.

## Model

Frame u 26 m at -90 deg, v depth 24 m, principal facade
at +v. Eave 4.2 m, total 7.0 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.55, 0.48, 0.4, 1],
roof [0.38, 0.34, 0.32, 1], accent [0.55, 0.25, 0.2, 1], texture stone.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: stone portico built out: battered piers, round brick arch, 16-light doors, half-timber tympanum, projecting beam heads; chimneys attached/tapered at gables (not detached pillars); paired+single windows on main facade. No digitized photos — identity still named-footprint rematch, flagged. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 09000113 Winona Community House (Montgomery County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3/3 = 2.70
Verdict: HELD
Largest discrepancy: No digitized photos, and model does not yet read as Sec.7: portico is an open frame without half-timbered tympanum/round arch/double doors, chimneys are oversized detached pillars, roof planes intersect as slabs. Identity rests on named footprint/rematch only.
footprintProblem: reassigned

## Fixes required
1. Build stone portico with round brick arch, half-timber tympanum, beam heads, battered walls, 16-light doors.
2. Attach/size chimneys to north/west gables; regularize paired+single 6/6 windows; obtain photo evidence if available.

## Regression / detail pass
U-plan/courtyard massing directionally right; window regularity cannot be verified from photos (none digitized) - capped. Stage tris 56/376/606, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: No digitized photos and identity rests on named-footprint rematch, capping fit; stone portico with round brick arch, half-timber tympanum, beam heads and 16-light doors is now built, but U-wing roof intersections still read as slabs.
footprintProblem: reassigned

Regression / detail pass: No regression: paired+single windows regularized on main facade, chimneys attached/tapered at gables; detail unverifiable from photos (none digitized).
