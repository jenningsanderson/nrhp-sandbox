---
nrhp_ref: 05000898
name: Clover Pass School
state: alaska
county: Ketchikan Gateway
city: Knudson Cove
address: Potter Rd. off Knudson Cove Rd.
gers_id: 164daf2f-ad49-4643-afb7-8f43c21109ab
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -131.79199069999999
lat: 55.4720976
eave_height_m: 3.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000898
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.79199069999999
  lat: 55.4720976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e27c4512587960c08b0343b170bc4b40b2513129597960c0d3cfe5176fbc4b403b527de7577960c09a8125b26abc4b406b7d91d0567960c052b5824b6cbc4b40e27c4512587960c08b0343b170bc4b40
  bbox:
  - -131.7921339
  - 55.4720061
  - -131.7918475
  - 55.4721891
publishable: false
---

# 05000898 - Clover Pass School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "one-story, wooden structure is rectangular. Originally it was a single room structure but a small gabled entry was added shortly after it was built"
- "A bank of five original double-hung windows is located along the southern side"
- "The roof is a simple gable roof with exposed rafters" + corrugated metal over original; shiplap siding; stands on pilings.
- Photo p.1: front of school — white shiplap, gabled entry right, sign board, one visible window left.

## Match decision

Nearest candidate 164daf2f at 23.4m (score 16.6, assumptive <=25m flagged); 177m2/17.8x10.0m is larger than a one-room school, footprintProblem=too-big. Next candidate 277m2 at 31.7m rejected (farther, larger). Rural site, few nearby houses, so identity is plausible but not proven.
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: one-room body on pilings + gabled entry, gable roofs.
2. Openings: five-window south bank, two north windows + rear door, entry window/door/sash, gable-end window.
3. Materials/refinement: pilings, sign board, entry steps, stove flue, skirt band.

5. Judge fix (stage 5): entry window/door swapped to documented north-window/south-door sides (photo left/right), five-window bank moved to the south side and rear door to the north wall, entry sash to the south entry wall, sign flattened onto the gable front, exposed rafter tails added, gables steepened (ridge 5.9m). Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping. Identity/placement remain assumptive and footprint too-big; no footprint pass claimed.

## Palette / heights

White shiplap, galvanized corrugated roof, dark trim. Eave 3.2m, ridge 5.4m.

## Gaps

- Assumptive match; footprint too-big for the school — placement approximate.
- Outhouses (non-integrity) not modelled; window sizes from text/photo only.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): FAIL/held, mean 3.3. Stage-5 fix above addresses its largest discrepancy/fix list. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.5), footprintProblem `too-big`.
