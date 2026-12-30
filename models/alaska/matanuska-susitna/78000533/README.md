---
nrhp_ref: '78000533'
name: Teeland's Country Store
state: alaska
county: Matanuska-Susitna
city: Wasilla
address: Mile 42 George Parks Hwy. and Knik Rd.
gers_id: 559d4113-55b0-49aa-998b-d18684cdc4ef
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -149.440952375
lat: 61.5812342
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000533
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.440952375
  lat: 61.5812342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000074147ab1aae62c0018750a566ca4e405dd438e51bae62c07de47beb68ca4e40f4250ae31dae62c0fc87992265ca4e40a1a014ad1cae62c0b0ae0ad462ca4e40074147ab1aae62c0018750a566ca4e40
  bbox:
  - -149.4411483
  - 61.581141
  - -149.4407555
  - 61.5813269
publishable: false
---

# 78000533 - Teeland's Country Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'rectangular building originally measured 23 by 75 feet... corrugated sheet metal... front had large windows and a narrow wood porch, with the door in the center'; small log structure attached at back; second floor/attic storage ~6ft
- Photo p.1: tall false-front parapet with TEELAND'S COUNTRY STORE sign, corrugated metal walls, storefront windows, awning on posts, log annex at left

## Match decision

nearest candidate 203m2/18.5x11.2m diagonal at 14m, named speedway (gas-station reuse): wrong-shape for documented 23x75ft store + log annex; documented false-front store modeled inside it; 794m2 candidate at 15m rejected
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long corrugated-metal store block + log annex, flat roof.
2. Openings: storefront windows, center door, awning posts.
3. Materials: corrugated metal, false-front sign parapet, log annex.
4. Independent judge review (JUDGE.md), HELD 3.5/3.0/3.5/3.0/2.0 = 3.00.
5. Stage 5 fix: lengthened store 18->20m toward documented 23x75ft, log-course annex walls, sloped corrugated roof behind parapet (was flat slab), side windows cut 4->2; footprint wrong-shape kept. Candidate = stage 5.

## Palette / heights

Wall [0.62, 0.6, 0.56, 1], roof [0.45, 0.44, 0.42, 1], accent [0.16, 0.18, 0.2, 1], texture siding. Eave 4.6m, total 6.8m.

## Gaps

- Footprint wrong-shape (diagonal gas-station polygon); store oriented along footprint long axis, sign lettering not modeled

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/3.0/3.5/3.0/2.0 = 3.00; footprintProblem `wrong-shape`. Fix: Lengthen to documented plan if footprint allows, log annex walls, corrugated texture, verify orientation in diagonal outline; keep wrong-shape.

Stage-5 fix applied 2026-12-30 by fix agent: lengthened store 18->20m toward documented 23x75ft, log-course annex walls, sloped corrugated roof behind parapet (was flat slab), side windows cut 4->2; footprint wrong-shape kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `wrong-shape`.
