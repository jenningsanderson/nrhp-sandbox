---
nrhp_ref: '94001447'
name: Hartford Library
state: vermont
county: Windsor
city: Hartford
address: 217 Main St.
gers_id: 390537bb-cc2c-4d26-8829-eee48d77fe10
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick first story/clapboard
  upper restored, tower widened/integrated with arched sash and finial, arched pedimented porch, voussoirs
  and sills added, no regression; still held: upper clapboard is flat cream, tower still narrow, identity
  reassigned by name with inferred tower corner.'
lon: -72.34269558000001
lat: 43.6614992
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001447
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick first story/clapboard
    upper restored, tower widened/integrated with arched sash and finial, arched pedimented porch, voussoirs
    and sills added, no regression; still held: upper clapboard is flat cream, tower still narrow, identity
    reassigned by name with inferred tower corner.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: assumptive-flagged reassignment, name+size converge; tower corner inferred southeast,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.34269558000001
  lat: 43.6614992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006379fc83ed1552c0a338ec63aad44540dac3036fed1552c01286014baed445403ec857a7ef1552c0ee395563aed44540c77d50bcef1552c014ac167daad445408c378d48ef1552c0972e0e78aad445406379fc83ed1552c0a338ec63aad44540
  bbox:
  - -72.3427573
  - 43.6614499
  - -72.3426168
  - 43.6615719
publishable: false
---

# 94001447 — Hartford Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.5/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Hartford Library brick + clapboard exterior, hipped asphalt roof, first-story granite sills/jack arches cream Roman-brick voussoirs (Section 7).
- Two-story square Queen Anne tower southeast corner, pyramidal asphalt roof finial.
- Granite steps, pedimented shingled arched porch central entry. Photos viewed.

## Match decision

reassigned by exact name: 390537bb 'Hartford Library' (144m2, h11.5) 6.7m; top 1185m2 point-in footprint is merged neighbours, rejected. Chosen 390537bb-cc2c-4d26-8829-eee48d77fe10 score 58.3, dist 6.7m,
area 144.7m2, Overture height 11.5, name 'Hartford Library',
evidence ['dist 6.7m', "name-sim 1.00 'Hartford Library'"]. Anchor = footprint ring vertex-mean
(-72.34269558000001, 43.6614992), never the NRHP point [-72.34253493299997, 43.66154769100007].
Footprint problem: assumptive-flagged reassignment, name+size converge; tower corner inferred southeast, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/hip 10.0m, tower 13.4m; Overture height 11.5m.
4. Judge gate (stage 3, HELD mean 2.5/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Brick first story / clapboard upper story restored (trim upper volume with sash reinstated on all elevations), southeast tower widened and integrated with arched tower sash, pyramidal cap and finial, arched pedimented entrance porch with granite steps replacing the pyramid slab, cream Roman-brick voussoir arches and granite sill strips on the first story; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
