---
nrhp_ref: '78000514'
name: Anderson, Oscar, House
state: alaska
county: Anchorage
city: Anchorage
address: 4th Ave. extended
gers_id: 056294f4-1748-46fa-b1f2-c927fb530154
status: finished
held_reason: null
lon: -149.905980975
lat: 61.21856725
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000514
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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
  lon: -149.905980975
  lat: 61.21856725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b49c3a45fdbc62c0af415f7afb9b4e408a761552febc62c04401367bfb9b4e4054d68052febc62c05778978bf89b4e40994c7045fdbc62c0c2b8c08af89b4e40b49c3a45fdbc62c0af415f7afb9b4e40
  bbox:
  - -149.9060452
  - 61.2185224
  - -149.9059168
  - 61.2186121
publishable: true
---

# 78000514 - Anderson, Oscar, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 20x40ft 1.5-story bungalow, front and rear gables, west dormer, wood shingle roof and siding under dormers, indented SE porch, bay window, brick fireplace chimney
- Photo: pale siding, steep shingle gable roof, front porch with columns, dormer

## Match decision

point-in named Oscar Anderson House footprint 69m2/9.9x6.9m, h6.14; documented 20x40ft bungalow converges
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 1.5-story bungalow block on named footprint.
2. Openings: front door/windows, bay window, dormer.
3. Materials: pale siding/shingles, shingle roof, brick chimney, porch columns.

## Palette / heights

Wall [0.84, 0.8, 0.72, 1], roof [0.38, 0.35, 0.32, 1], accent [0.45, 0.24, 0.18, 1], texture clapboard. Eave 4.3m, total 6.9m.

## Gaps

- Indented porch shown as attached porch roof; bay simplified

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/4.5), footprintProblem `none`.
