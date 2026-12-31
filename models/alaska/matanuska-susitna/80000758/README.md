---
nrhp_ref: '80000758'
name: Wasilla Elementary School
state: alaska
county: Matanuska-Susitna
city: Wasilla
address: Off AK 3
gers_id: aa3483b1-23cd-4b21-9e64-bcbef5198f8a
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.4399168
lat: 61.5818302
eave_height_m: 3.3
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000758
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 1.5
  footprint_fit: 1.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.4399168
  lat: 61.5818302
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003615f3bd10ae62c0088ac4a97bca4e40158843db16ae62c0df0a17a87bca4e404b28d8da16ae62c034492c2977ca4e406cb587bd10ae62c05ec8d92a77ca4e403615f3bd10ae62c0088ac4a97bca4e40
  bbox:
  - -149.4402901
  - 61.5817615
  - -149.4395435
  - 61.5818989
publishable: false
---

# 80000758 - Wasilla Elementary School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/1.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'one-room rectangular, wood-framed gable-roofed building, approximately 22 ft. x 36 ft... white-painted horizontal siding, trim and gable-end brackets... wood windows are horizontal sliding sash'
- Photo p.1: white siding, dark gable roof, door with glass panel on long wall, windows boarded/shaded

## Match decision

nearest candidate 606m2/39.5x15.2m at 6m vs documented 22x36ft (73m2) one-room school moved to historic park 1979: footprint too-big/merged park complex, documented school modeled inside it
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented 11x6.6m one-room block inside footprint, gable roof.
2. Openings: sliding-sash windows, long-wall door.
3. Materials: white siding, dark roof, gable brackets, steps.
4. Independent judge review (JUDGE.md), HELD 3.5/3.0/3.0/3.5/1.5 = 2.90.
5. Stage 5 fix: horizontal sliding-sash proportions (wider/shorter 1.35w, 1.5-2.65, proud mid-rail); placement in merged park outline unverified, footprint too-big kept. Candidate = stage 5.

## Palette / heights

Wall [0.88, 0.87, 0.83, 1], roof [0.34, 0.33, 0.32, 1], accent [0.18, 0.2, 0.22, 1], texture clapboard. Eave 3.3m, total 5.3m.

## Gaps

- Footprint too-big/merged (606 vs 73m2 documented); school position within park polygon approximate

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/3.0/3.0/3.5/1.5 = 2.90; footprintProblem `too-big`. Fix: Verify school position/orientation within park complex or rematch; sliding-sash proportions; footprint flag caps score regardless.

Stage-5 fix applied 2026-12-30 by fix agent: horizontal sliding-sash proportions (wider/shorter 1.35w, 1.5-2.65, proud mid-rail); placement in merged park outline unverified, footprint too-big kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/1.5), footprintProblem `too-big`.
