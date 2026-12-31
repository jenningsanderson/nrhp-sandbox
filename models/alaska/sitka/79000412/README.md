---
nrhp_ref: '79000412'
name: Cable House and Station
state: alaska
county: Sitka
city: Sitka
address: Lincoln St.
gers_id: 43aefc77-5731-49b1-a75f-f474f5434718
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.33930009375
lat: 57.04859118125
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000412
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33930009375
  lat: 57.04859118125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000078521509dcea60c09dddb5df35864c40a1a3b0e6dbea60c06d872b0c36864c40935dc4d2dbea60c0d96b30c335864c40ce8f1a6edbea60c0f66a364536864c40dd90eb4bdbea60c056e938c835864c407578639cdaea60c04ff8b6aa36864c403df8e4bcdaea60c0de3cd52137864c4099ad0672daea60c04f0c248337864c4016421889daea60c007a2ddd737864c401f27f15edaea60c0d146640e38864c40f8f7be5ddbea60c0e7340bb43b864c40e67228e8dbea60c011ce5d013b864c4054ef5f0fdcea60c07cc6cf903b864c40c811c6aadcea60c0f42a7cc73a864c4024f5f983dcea60c0b3b1b7393a864c404402fc09ddea60c05ac8128c39864c4078521509dcea60c09dddb5df35864c40
  bbox:
  - -135.3394823
  - 57.0485157
  - -135.3391566
  - 57.048697
publishable: false
---

# 79000412 - Cable House and Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'shaped building, 40 feet on each side, two stories and an attic, under a low hip roof, concrete block foundation'
- 'exterior aluminum drop siding... hip roof sheathed by wood shingles'; entry porch with smaller emulation of roof lines on two squared pillars
- Photo: white two-story square house, low hip roof, paired windows, small hipped entry porch

## Match decision

named The Cable House 245m2 at 93m; documented 40x40ft (149m2) square, footprint includes additions; documented square modeled
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented 40x40ft two-story+attic square, low hip roof.
2. Openings: four bays per face, paired front windows, central entry.
3. Materials: white drop siding, shingle hip roof, hipped entry porch, foundation.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.87, 0.86, 0.82, 1], roof [0.38, 0.36, 0.34, 1], accent [0.16, 0.18, 0.2, 1], texture siding. Eave 6.4m, total 8.8m.

## Gaps

- Footprint too-big/irregular vs documented square; NRHP point 93m from named footprint

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 4.0 / 3.5 / 3.0 / 3.5 / 2.0, mean 3.20, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): documented 40 ft square kept with no inflation to outline; entry porch enlarged and centred on two squared pillars with entablature, hipped emulation roof, deck and steps; paired windows all faces; proud openings, panelized walls, wall baseColorFactor; too-big and anchor unverified kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
