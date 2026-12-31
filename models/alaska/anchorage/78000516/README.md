---
nrhp_ref: '78000516'
name: Federal Building-U.S. Courthouse
state: alaska
county: Anchorage
city: Anchorage
address: 605 W. 4th Ave.
gers_id: d9387ed2-87da-4131-a02b-7c0303fa62c7
status: finished
held_reason: null
lon: -149.89441069333333
lat: 61.218974036666665
eave_height_m: 10.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000516
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89441069333333
  lat: 61.218974036666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000bbe35eaaa3bc62c04391eee7149c4e40d8385101a6bc62c072158bdf149c4e40344a97fea5bc62c0b7eba529029c4e403bc8ebc1a4bc62c04cab7c2a029c4e405518b6c1a4bc62c03bfe0b04019c4e40cd3747c2a3bc62c0d0bde204019c4e40a7b228eca2bc62c0657db905019c4e40c102f3eba2bc62c08fe8f92e009c4e40927131ab9cbc62c089e30a39009c4e40772167ab9cbc62c0c485f2f4009c4e40da3a38d89bbc62c0ee04a0f6009c4e405776c1e09abc62c0ac4324f9009c4e40d2e5cde19abc62c0e198654f029c4e40347568a299bc62c0c9569753029c4e403a9160aa99bc62c0d655815a0c9c4e407cc509029abc62c04196aa590c9c4e402bd5aa029abc62c0becbfbee0c9c4e40ab2c65749bbc62c0ac8e1ce90c9c4e40fb1cc4739bbc62c0d655815a0c9c4e40d729a09a9cbc62c059d878550c9c4e40579e9b919cbc62c0eb68c130059c4e40a3bfe14f9ebc62c01bed5d28059c4e402c5ed1529ebc62c050560c57079c4e40ee6536239ebc62c0e415e357079c4e40770426269ebc62c0a8678bb5099c4e406ef4d6659dbc62c0fb65e6b8099c4e40987384679dbc62c0a12e52280b9c4e40fdbe7ff3a2bc62c0c57afe0f0b9c4e40335f14f3a2bc62c01ef4119d0a9c4e4011d9ac9fa3bc62c060b58d9a0a9c4e40bbe35eaaa3bc62c04391eee7149c4e40
  bbox:
  - -149.8952643
  - 61.2187556
  - -149.8937542
  - 61.219388
publishable: true
---

# 78000516 - Federal Building-U.S. Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- U-shaped New Deal Concrete federal building, 255ft along 4th Ave, wing along G St, 60ft-wide wings, three floors plus penthouse tower entrances SE/SW, long vertical windows, flat roof
- Photo: white concrete 3-story U block, vertical window strips, entrance towers

## Match decision

named Federal Building footprint 3242m2/81.9x69.8m at 4.0m, h9.78; U-shaped plan in footprint
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: U-shaped three-wing block on named footprint.
2. Openings: long vertical windows three floors, tower entrances.
3. Materials: white New Deal concrete, flat roof, cornice band.

## Palette / heights

Wall [0.86, 0.85, 0.81, 1], roof [0.48, 0.47, 0.45, 1], accent [0.2, 0.23, 0.27, 1], texture stucco. Eave 10.2m, total 13.6m.

## Gaps

- U wings approximated as three bars inside footprint polygon; penthouse towers simplified

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.80 (massing/openings/features/materials/footprint 2.5/2.5/3.0/3.5/2.5), footprintProblem `wrong-shape`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Rebuilt as ONE continuous U filling the named footprint: 18 m (60 ft) wings, base bar on the north edge, west and east wings running south with open courtyard (was L plus detached narrow bar); penthouse entrance towers integrated at both wing-end corners with doors; three floors of tall vertical windows on outer and courtyard faces; cornice/base bands following the U.

Unaddressed / still open: Footprint's mid-east infill mass (between courtyard and east wing) not modelled as part of the documented U — wrong-shape/merged element remains; judge to confirm U reading.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.5), footprintProblem `none`.
