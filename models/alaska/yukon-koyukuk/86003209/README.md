---
nrhp_ref: '86003209'
name: Upper East Fork Cabin No. 29
state: alaska
county: Yukon-Koyukuk
city: Denali National Park & Preserve
address: Near the E fork of the Toklat River at Mile 43 S of Park Rd.
gers_id: f433224b-36e8-4891-960d-7a0f4a91c173
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.78052865
lat: 63.5578543
eave_height_m: 2.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003209
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.78052865
  lat: 63.5578543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c48fd6bdfab862c012482ea468c74f40b252f7b7fab862c0782d7cd866c74f400fc69970f9b862c0c526e8e566c74f4021037976f9b862c05f419ab168c74f40c48fd6bdfab862c012482ea468c74f40
  bbox:
  - -149.7806081
  - 63.5578261
  - -149.7804492
  - 63.5578825
publishable: false
---

# 86003209 - Upper East Fork Cabin No. 29

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Patrol cabin (1929, Alaska Road Commission/NPS); site: storage shed near north wall, outhouse upslope east, recent small log cabin 100ft away; Murie wolf-study base 1940-41
- Section 7 description thin in digest; form modeled as Denali patrol-cabin type: log, gable roof, porch (flagged)

## Match decision

named East Fork Patrol Cabin 47.4m2/7.7x6.1m at 5.2m; patrol cabin + storage shed trace, footprint too-big for cabin alone
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: log patrol cabin + shed annex.
2. Openings: windows, porch door.
3. Materials: log walls, gable roof, porch posts.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.16, 0.13, 0.1, 1], texture log. Eave 2.6m, total 4.1m.

## Gaps

- Description thin: cabin dimensions/porch are patrol-cabin type inference; storage shed modeled as small annex

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Blank black shed replaced by small log storage shed with door and shed roof; porch roof sloped; log courses + porch rail.

Not addressed / residual: Section 7 thin: cabin dimensions/porch remain inference; footprint includes shed trace.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/3/3.5/2.5 = 3.20, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
