---
nrhp_ref: '90000878'
name: Lacey Street Theatre
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 504 Second Ave.
gers_id: 9bae5781-2d43-47cd-997f-d0a18585f2ee
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.71838615
lat: 64.84377565
eave_height_m: 11.5
total_height_m: 18.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000878.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000878.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000878
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.71838615
  lat: 64.84377565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000efa42a12f87662c0fe1b6aca04365040411a040c017762c01cae7a650336504050357a35007762c048c9062dff3550406f51c13cff7662c07d97ad50ff3550409b5434d6fe7662c078e0ad3dfd355040238216b7f67662c08ad2399afe355040efa42a12f87662c0fe1b6aca04365040
  bbox:
  - -147.7188778
  - 64.8435816
  - -147.7176166
  - 64.8440424
publishable: false
---

# 90000878 - Lacey Street Theatre

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/2.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Three-story reinforced concrete Art Deco, built-up roof, stepped-back design, incised horizontal lines; lot ~53x90ft; all windows/doors within 53ft of south end of facade

## Match decision

point-in-footprint 2216.1m2/55.7x47.6m h~8.1 merged downtown block; documented theatre on ~53x90ft lot modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-story stepped concrete theatre block.
2. Openings: south-end doors/windows, side windows.
3. Materials: concrete, incised horizontal bands, marquee slab.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.8, 0.75, 1], roof [0.45, 0.45, 0.44, 1], accent [0.2, 0.22, 0.25, 1], texture concrete. Eave 11.5m, total 18.1m.

## Gaps

- Merged footprint: theatre position/orientation provisional; auditorium volume stepped block inference

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

South facade rebuilt: stepped-back piers rising to central fin tower with vertical sign strip and stepped cap; marquee slab with fascia and soffit lights; side openings concentrated within south end, auditorium walls blank to north. Anchored to documented 53×90 ft auditorium/lot within merged polygon.

Not addressed / residual: 2,216.1 m² merged downtown-block footprint: placement provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/2.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3/2.5/2.5/3.5/2 = 2.70, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/2.5/3.5/3.5/2.0), footprintProblem `too-big`.
