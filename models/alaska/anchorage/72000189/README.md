---
nrhp_ref: '72000189'
name: Old St. Nicholas Russian Orthodox Church
state: alaska
county: Anchorage
city: Eklutna
address: Eklutna Village Rd.
gers_id: e592c2cb-67d7-4f9c-9379-feeb43ad8564
status: finished
held_reason: null
lon: -149.36149995
lat: 61.4609178
eave_height_m: 2.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000189
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.36149995
  lat: 61.4609178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005120a28790ab62c02a2389b9ffba4e4041bd74ee91ab62c0236019c000bb4e400b900d4992ab62c0c501f4fbfeba4e401bf33ae290ab62c0cbc463f5fdba4e405120a28790ab62c02a2389b9ffba4e40
  bbox:
  - -149.3616071
  - 61.4608752
  - -149.3613928
  - 61.4609604
publishable: true
---

# 72000189 - Old St. Nicholas Russian Orthodox Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Hand-hewn log church about 8x5m, two south double-sash 12-light windows, west enclosed porch with plank door, Greek cross on four-legged tower above porch, blank east end, low shingle gable roof from 2.5m
- Photos: dark log walls, low gable roof, small tower with pyramidal cap over west porch

## Match decision

named Old St. Nicholas Russian Orthodox Church footprint 63m2/9.8x6.4m at 1.6m; size converges with documented log church
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: log nave + west porch on named footprint.
2. Openings: two south windows, blank east, plank door.
3. Materials: hand-hewn logs, shingle gable, cross tower over porch.

## Palette / heights

Wall [0.42, 0.33, 0.24, 1], roof [0.34, 0.32, 0.3, 1], accent [0.85, 0.82, 0.74, 1], texture log. Eave 2.9m, total 7.6m.

## Gaps

- Four-legged tower simplified; log chinking not modeled

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.9 (massing/openings/features/materials/footprint 4.0/3.5/4.0/3.5/4.5), footprintProblem `none`.
