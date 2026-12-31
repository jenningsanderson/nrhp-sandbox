---
nrhp_ref: '86001900'
name: David, Leopold, House
state: alaska
county: Anchorage
city: Anchorage
address: 605 W. Second Ave.
gers_id: b5fd9d09-0ae3-4fec-a88d-a35d76de6a38
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.89383987000002
lat: 61.22073656
eave_height_m: 4.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001900
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89383987000002
  lat: 61.22073656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004c2a64f899bc62c0a2b19bbe439c4e40da82ef479bbc62c007edd5c7439c4e40e09ee74f9bbc62c0c26625523f9c4e40a82105aa9abc62c0daa8f34d3f9c4e405831a6aa9abc62c0a49531f43e9c4e40990cc7f399bc62c0271829ef3e9c4e40dbcd42f199bc62c068a55a55409c4e40eace13cf99bc62c0d3e58354409c4e406d510bca99bc62c0c0401020439c4e40ab49a6f999bc62c05500e720439c4e404c2a64f899bc62c0a2b19bbe439c4e40
  bbox:
  - -149.893959
  - 61.2206706
  - -149.8937731
  - 61.2208185
publishable: false
---

# 86001900 - David, Leopold, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.0/4.0/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 25x40ft 1.5-story bungalow, offset front gables for porch and main roof, broad gentle roof with deep bracket eaves, bay window, side porch and dormer to F St, flared base, clapboard, tri-color scheme (grey shades, white trim)
- Photos: grey clapboard bungalow, front gable porch on columns, bay window, dormer, bracketed eaves

## Match decision

nearest candidate 149m2/16.6x11.0m at 11.7m, h6.82, assumptive; documented 25x40ft house smaller, footprint too-big, documented house modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented bungalow inside footprint, broad gable roof.
2. Openings: porch door, bay window, side dormer.
3. Materials: grey clapboard, white trim/flared base, bracket eaves.

## Palette / heights

Wall [0.58, 0.6, 0.62, 1], roof [0.34, 0.33, 0.32, 1], accent [0.9, 0.89, 0.85, 1], texture clapboard. Eave 4.7m, total 7.3m.

## Gaps

- Footprint too-big; porch/bay extend beyond documented block inside polygon; tri-color simplified to grey/white

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.20 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Side windows regularised and darkened (were irregular/pale); flared base skirt in three stepped layers; bracketed eaves deepened/extended to rear and both ends; pale eave band completing the tri-colour scheme.

Unaddressed / still open: Footprint too-big/assumptive (149 m2 vs documented 25x40 ft) — documented size kept; outline at Second Ave/F St not re-verified this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.0/4.0/4.0/2.5), footprintProblem `too-big`.
