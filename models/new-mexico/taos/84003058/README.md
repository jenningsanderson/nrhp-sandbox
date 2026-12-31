---
nrhp_ref: '84003058'
name: Pierce-Fuller House
state: new-mexico
county: taos
city: Red River
address: High St.
gers_id: a7a8034c-3533-4683-8064-c96a3d189578
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.41077714
lat: 36.71173434
eave_height_m: 3.1
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003058
sculpt: sculpt.py
anchor:
  lon: -105.41077714
  lat: 36.71173434
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c76e55c84b5a5ac046b247a8195b4240751daa29495a5ac0faf25da5165b4240580a37cf475a5ac005f1cbaa195b424063af1cc6495a5ac09890c5ec1b5b424099f0f0434a5a5ac0401dead21a5b4240c2b4b97b4a5a5ac06ffdaa121b5b42402d6810d54a5a5ac010e1044b1a5b424015b078454b5a5ac02ee00acd1a5b4240c76e55c84b5a5ac046b247a8195b4240
  bbox:
  - -105.4108754
  - 36.7116286
  - -105.4106329
  - 36.7117897
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003058 — Pierce-Fuller House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Pierce-Fuller House: 1.5-story squared-log house half-notched/chinked concrete, square plan c.32x32ft four 16ft rooms, gabled metal terne roof pitch extending unbroken over facade porch wrapping SE corner, two central facade entrances, log-slab gables, large clapboard rear dormer c.1950, 1939 shed additions SW, exterior rock chimney south gable, brick walkway. Photo viewed: front looking NW, porch + chimney.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `a7a8034c-3533-4683-8064-c96a3d189578` v2, score 90.0, dist 0.0 m,
area 197.4 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Top candidate score90.0 point-in-footprint area197.4m2 vs 95m2 house - porch/additions/garage merged into footprint; identity by point.
Anchor = footprint ring vertex-mean (-105.41077714, 36.71173434), never the NRHP point
(-105.41080193899995, 36.71175554000007).
Footprint problem: porch/additions merged, footprint c.2x house plan.

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.51×14.63 m plan on footprint axes
   (u at -25.5°, front at +v), gable_u roof, eave 3.1 m / total 6.2 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.1 m / total 6.2 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Ashlar replaced by squared-log courses; square house volume distinct from stepped shed additions inside 2x footprint; porch under pitch wrapping SE on log columns; two central entrances; rock chimney at gable end; rear dormer. Remaining: addition split inferred.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Square log house made dominant inside the c.2x footprint; shed additions split and demoted with gaps; SE wrap porch with thicker log columns, two central entrances and windows enlarged and proud on the facade, stepped rock chimney, rear dormer; squared-log texture with bolder chinking bands and explicit baseColorFactor. Addition split is inferred placement, not documented fact. Remaining: footprint c.2x documented house plan.
