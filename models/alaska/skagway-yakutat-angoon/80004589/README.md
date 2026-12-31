---
nrhp_ref: '80004589'
name: St. John the Baptist Church
state: alaska
county: Skagway-Yakutat-Angoon
city: Angoon
address: In Angoon
gers_id: 39bcc23c-8d6f-41d8-ad0c-856b2d908078
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -134.586985625
lat: 57.503534875
eave_height_m: 4.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004589
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.586985625
  lat: 57.503534875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4a92050c7d260c0cb5c2a8073c04c40c60d0929c9d260c0b8b7b64b76c04c408124ecdbc9d260c0a7c8c62874c04c4064703903c8d260c04f2d115e71c04c40c4a92050c7d260c0cb5c2a8073c04c40
  bbox:
  - -134.587141
  - 57.5034597
  - -134.5868302
  - 57.5036101
publishable: false
---

# 80004589 - St. John the Baptist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/4.0/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'main chamber... measuring 37'10.5" in length and 21'2" in width'; 'medium low-angle gable roof capped by a quadrangular cupola... pyramidal roof, from which spires a R.O. cross'
- 'at the west (entry) end... rectangular tower, 8'2" in depth and 8'6.5" in width, which houses an entryway and bell tower of a partially exposed octagonal design, surmounted by a low-angle pyramidal roof'
- Photo p.1: white siding, steep gable end with bracketed eaves and cross, onion-like cupola/belfry with Orthodox cross at far end

## Match decision

named St. John the Baptist Orthodox Church at 63m, 146m2/16.5x8.9m vs documented ~91m2 (37.8x21.2ft nave + 8.2ft tower): footprint too-big, documented church modeled inside it
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented nave + west bell tower inside named footprint.
2. Openings: three windows long walls, two gable end, tower door.
3. Materials: white siding, gray roof, cupola + belfry with Orthodox crosses, eave brackets.
4. Independent judge review (JUDGE.md), HELD 3.5/3.0/3.5/4.0/2.5 = 3.30.
5. Stage 5 fix: squared main cupola (quadrangular drum + pyramidal roof, was octagonal cone), exposed octagonal tower belfry above hip, gable-end windows cut 2->1 per photo; footprint too-big kept. Candidate = stage 5.

## Palette / heights

Wall [0.89, 0.88, 0.84, 1], roof [0.42, 0.44, 0.45, 1], accent [0.18, 0.2, 0.22, 1], texture clapboard. Eave 4.2m, total 9.2m.

## Gaps

- Footprint too-big (146 vs ~91m2 documented); cupola/belfry onion profiles approximated with octagonal cones; NRHP point 63m from named footprint

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/3.0/3.5/4.0/2.5 = 3.30; footprintProblem `too-big`. Fix: Square the main cupola, expose tower belfry correctly, verify window counts per elevation; keep too-big flag until outline split.

Stage-5 fix applied 2026-12-30 by fix agent: squared main cupola (quadrangular drum + pyramidal roof, was octagonal cone), exposed octagonal tower belfry above hip, gable-end windows cut 2->1 per photo; footprint too-big kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/4.0/4.0/2.5), footprintProblem `too-big`.
