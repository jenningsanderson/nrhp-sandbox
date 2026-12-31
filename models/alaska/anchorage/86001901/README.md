---
nrhp_ref: '86001901'
name: Kimball's Store
state: alaska
county: Anchorage
city: Anchorage
address: 500 and 504 W. Fifth Ave.
gers_id: f39f3285-53a3-4a5d-b388-842095d29a27
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.89171556000002
lat: 61.21732591
eave_height_m: 6.9
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001901
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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
  lon: -149.89171556000002
  lat: 61.21732591
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d1e638b789bc62c0bd2e0d0dd59b4e408d73e5fd89bc62c0e6adba0ed59b4e408460fa038abc62c0e4086355ce9b4e40db2ad20e89bc62c0900a0852ce9b4e402b1b310e89bc62c0c679eef3ce9b4e40885d256988bc62c0073b6af1ce9b4e40bdfdb96888bc62c0780ab952cf9b4e40ff4b080c88bc62c04e8b0b51cf9b4e40ed0e290688bc62c016325706d59b4e40e4b3869c88bc62c040b10408d59b4e40d1e638b789bc62c0bd2e0d0dd59b4e40
  bbox:
  - -149.8918476
  - 61.2172339
  - -149.8916045
  - 61.2174395
publishable: false
---

# 86001901 - Kimball's Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/4.0/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 60x40ft wood-frame store, false front to north, six bays/two storefronts, display windows with transoms, skirt roof, plain false front with horizontal siding, frieze and boxed soffit
- Roof slants from 2-story east to 1-story west, east seventh bay, arctic entry west
- Photos: white false-front store, KIMBALL'S/Gold Pan signs, storefront awnings, corner entry

## Match decision

exact-name Kimball Building pool footprint 275m2/23.1x14.5m, h4.56, 368m from NRHP point; documented 60x40ft store smaller, footprint too-big, documented store modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented store inside named footprint, false front north.
2. Openings: display storefronts, upper windows, arctic entry.
3. Materials: white horizontal siding, sign board/frieze, skirt awning on posts.

## Palette / heights

Wall [0.88, 0.86, 0.81, 1], roof [0.44, 0.42, 0.4, 1], accent [0.16, 0.18, 0.2, 1], texture clapboard. Eave 6.9m, total 8.8m.

## Gaps

- Footprint too-big; sign lettering not modeled; slanted roof simplified to flat behind false front

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.10 (massing/openings/features/materials/footprint 3.0/3.5/3.0/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Slanted roof modelled behind the false front, falling from two-storey east to one-storey west (was flat); transom band divided per bay over the storefront; east seventh display bay added; regular side windows both elevations/floors.

Unaddressed / still open: Footprint too-big (275 m2 vs documented 60x40 ft) — documented size kept; outline not rechecked this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/4.0/3.5/3.5/2.5), footprintProblem `too-big`.
