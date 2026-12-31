---
nrhp_ref: '82000334'
name: Sacred Hearts of Jesus and Mary Church
state: idaho
county: canyon
city: Parma
address: 608 7th St.
gers_id: e559f04a-a6f0-442d-8d67-d1f902b9cbff
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: medium-high
lon: -116.938148429
lat: 43.787456214
eave_height_m: 4.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000334
sculpt: sculpt.py
anchor:
  lon: -116.938148429
  lat: 43.787456214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008900f1040c3c5dc0d4af1985c9e445409521d8020c3c5dc0f9b94670c8e44540d1706f230a3c5dc03476d377c8e44540c54f88250a3c5dc03a1966b2c9e445400126ba78093c5dc0f857eab4c9e445405424157c093c5dc0c2244b9ccbe44540c683d2bc083c5dc08063cf9ecbe4454019822dc0083c5dc049303086cde4454090e0a183093c5dc0f631d582cde445404e1f2686093c5dc0848a60d2cee44540ee3b2b0e0c3c5dc01f4f26c9cee4454071be22090c3c5dc038f988f3cbe4454000ec376e0c3c5dc00f7adbf1cbe44540172e066a0c3c5dc0ab306c83c9e445408900f1040c3c5dc0d4af1985c9e44540
  bbox:
  - -116.9382587
  - 43.7873669
  - -116.9380333
  - 43.7875617
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000334 — Sacred Hearts of Jesus and Mary Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

frame bungalow church 26x50ft rectangle, steepled belfry crossed gables set back on ridge near apex front-facing gable, outset enclosed gabled porch, gables figure-four brackets, exposed rafters, openings pointed-arched lancet sash four bays sides, secondary entrance left rear, square shingle flared base shiplap to eaves shingle belfry/tall tent steeple cross, concrete foundation stoop. Photo view from west-northwest.

## Match decision

nearest outline dist3.0m area293m2 vs documented 121m2 church; historic 15.2x7.9m inset in north part of merged outline, south addition demoted.
Anchor = footprint ring vertex-mean (-116.938148429, 43.787456214), never the NRHP point
(-116.93822367499996, 43.787587777000056). Overture 2026-12-16.0, GERS e559f04a-a6f0-442d-8d67-d1f902b9cbff v4,
score 37.0, dist 3.0m, area 292.9m2.
footprintProblem: too-big. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.2 m / total 13.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.84, 1], roof [0.34, 0.3, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture wood.
Gaps: addition form demoted; belfry crossed gables simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Nave roof ridge lowered from 13.1 m (steeple height) to 7.6 m moderate pitch; belfry raised on a flared base seated on the ridge (walls 5.8-9.4 m, lancet lights on three faces) with tall tent steeple to 12.6 m and cross to 13.4 m total; demoted addition slab shrunk to 10x6.5 m/1.25 m. footprintProblem: too-big. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.0/3.5/2.5/4.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Belfry and tent steeple are squashed into the overly steep nave roof and the demoted addition slab remains prominent
footprintProblem: too-big

Final scores: 4.0/4.0/3.5/4.0/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Belfry crossed gables are simplified to a wide pyramid tent, shorter and broader than the tall slender steeple
footprintProblem: too-big
