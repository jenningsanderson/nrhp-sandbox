---
nrhp_ref: '91000777'
name: Puhl House
state: alaska
county: Matanuska-Susitna
city: Palmer
address: 13151 E. Scott Rd.
gers_id: cb61b92f-16db-4822-9405-1b7b5acc94f0
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.1365797
lat: 61.6107749875
eave_height_m: 3.1
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000777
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
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.1365797
  lat: 61.6107749875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ad37c53e5ca462c0a72ecf392ece4e4033c8b83d5ca462c0ac2d86bc2fce4e40a2b3716961a462c0d0a744c82fce4e401c237e6a61a462c030b6b52a2ece4e407e5358a960a462c0063708292ece4e40a8d205ab60a462c0851ca55c2bce4e40472701205da462c0496018552bce4e401ea8531e5da462c0d1ad7c3b2ece4e40ad37c53e5ca462c0a72ecf392ece4e40
  bbox:
  - -149.1368916
  - 61.6106974
  - -149.1362599
  - 61.6108332
publishable: false
---

# 91000777 - Puhl House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'one-story log building, rectangular, measures 35 x 25 ft, rectangular entry vestibule on west side; roofs rolled asphalt; open eaves, rafter ends, plain fascia; full-round saddle-notched logs, oakum chinking'
- 'most windows large 6/6 multi-pane double-hung in plain wide frames; original four-plank colony door on south side'
- Photo p.1: horizontal log walls, dark gable roof, paired windows flanking south door, gable-end windows

## Match decision

nearest candidate 400m2/33.5x15.2m at 10m vs documented 35x25ft log house (81m2): footprint too-big/merged farmstead, documented house modeled inside it; 180m2 candidate at 39m rejected as farther
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented log house + west vestibule inside footprint, gable roof.
2. Openings: large 6/6 windows, south colony door.
3. Materials: full-round logs, rolled-asphalt roof, rafter tails, chimney.
4. Independent judge review (JUDGE.md), HELD 3.5/2.5/3.0/3.5/2.0 = 2.90.
5. Stage 5 fix: two south windows flanking colony door (centre overlap removed), undocumented chimney removed, gable-end windows 2->1/end; footprint too-big kept. Candidate = stage 5.

## Palette / heights

Wall [0.52, 0.42, 0.32, 1], roof [0.3, 0.29, 0.28, 1], accent [0.85, 0.83, 0.78, 1], texture log. Eave 3.1m, total 5.4m.

## Gaps

- Footprint too-big/merged farmstead; house position within polygon approximate

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/2.5/3.0/3.5/2.0 = 2.90; footprintProblem `too-big`. Fix: Two south windows flanking colony door, remove/evidence chimney, verify placement in farmstead outline; keep too-big.

Stage-5 fix applied 2026-12-30 by fix agent: two south windows flanking colony door (centre overlap removed), undocumented chimney removed, gable-end windows 2->1/end; footprint too-big kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
