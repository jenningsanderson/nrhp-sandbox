---
nrhp_ref: '95001299'
name: Windfall Harbor Shelter Cabin
state: alaska
county: Skagway-Yakutat-Angoon
city: Angoon
address: Admiralty Island National Monument
gers_id: 8da50cc2-9992-4f99-ac2e-9b5f840b2ab9
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -134.308214075
lat: 57.835249575
eave_height_m: 2.1
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001299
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
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.308214075
  lat: 57.835249575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004858af7ddcc960c0a18fe854e8ea4c4057427749dcc960c0b2f4a10beaea4c405992f249ddc960c0a06f0b96eaea4c4065f8f47dddc960c0fa4a7bdee8ea4c404858af7ddcc960c0a18fe854e8ea4c40
  bbox:
  - -134.3082876
  - 57.8352152
  - -134.3081405
  - 57.835284
publishable: false
---

# 95001299 - Windfall Harbor Shelter Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'three-sided Adirondack shelter cabin with a peeled log superstructure' and shake walls/roof (CCC, Admiralty Island Canoe Route)
- Photo p.1: open front with diagonal log braces, shake shed roof with raised rear slope, log posts, bunk platform inside

## Match decision

only Overture candidate within search radius: isolated 45m2/7.5x6.0m footprint 87m from NRHP point in wilderness; identity inferred, flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: rectangular three-sided shelter, shed shake roof.
2. Openings: open front recess, log corner posts.
3. Materials: shake walls/roof, peeled-log posts, bunk platform.
4. Independent judge review (JUDGE.md), HELD 2.0/2.0/2.0/3.0/2.0 = 2.20.
5. Stage 5 fix: rebuilt open three-sided shelter: front wall/fake slab/gable removed, shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Candidate = stage 5.

## Palette / heights

Wall [0.52, 0.44, 0.34, 1], roof [0.45, 0.4, 0.34, 1], accent [0.16, 0.14, 0.12, 1], texture shingle. Eave 2.1m, total 3.5m.

## Gaps

- Unsure-match (87m, sole isolated footprint); open front shown as dark recessed panel, diagonal braces simplified, saltbox/shed roof simplified to gable; footprint larger than typical shelter

## Judge reviews

Independent judge (JUDGE.md): HELD, 2.0/2.0/2.0/3.0/2.0 = 2.20; footprintProblem `unsure-match`. Fix: Rebuild as three-sided shelter: remove front wall, shed+raised-rear shake roof, chunky log posts and diagonal braces, visible bunk; verify match identity.

Stage-5 fix applied 2026-12-30 by fix agent: rebuilt open three-sided shelter: front wall/fake slab/gable removed, shed+raised-rear shake roof, log posts/lintel/diagonal braces, visible bunk; unsure-match kept. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `unsure-match`.
