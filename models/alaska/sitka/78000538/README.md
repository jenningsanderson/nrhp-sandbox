---
nrhp_ref: '78000538'
name: St. Peter's Church
state: alaska
county: Sitka
city: Sitka
address: 611 Lincoln St.
gers_id: 86e94b10-1767-443d-92eb-38a6ac25e039
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.32824396666666
lat: 57.05146680833334
eave_height_m: 4.6
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000538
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
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.32824396666666
  lat: 57.05146680833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002d5f97e17fea60c0b27f434d99864c402cb583b681ea60c0227da4d299864c40647a1dcc81ea60c023b1ee6998864c4017539f9a81ea60c041f8ab5b98864c40c7a75bd181ea60c0b4bffdca94864c40917d906581ea60c0310ff4ab94864c407f57ba7181ea60c03d3377e393864c4014483fd080ea60c0430a54b593864c400c1e4bc480ea60c00d67237c94864c4000732d5a80ea60c01f76f05d94864c401b7edc2380ea60c006b2e8e797864c401534d2f77fea60c04d7853db97864c402d5f97e17fea60c0b27f434d99864c40
  bbox:
  - -135.3283469
  - 57.0513827
  - -135.3281105
  - 57.0515693
publishable: false
---

# 78000538 - St. Peter's Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- '30 x 50 feet inside, composite gothic style... framework to 9 feet filled with stone... stained shingles above... small belfry on roof'
- 'large nine panel centre pointed window' altar wall; rows of stained-glass small windows; entry porch
- Photo: steep-roofed stone/shingle chapel, tall spired belfry at front, pointed windows, See House behind

## Match decision

named Saint Peters by the Sea 213m2 at 39m chosen over 20m2 fragment at 21m
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: steep gabled nave + entry porch block, front belfry.
2. Openings: pointed stained-glass side windows, great altar window, west door.
3. Materials: stone walls, dark shingle roof, spired belfry with cross.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.55, 0.5, 0.44, 1], roof [0.34, 0.3, 0.27, 1], accent [0.2, 0.28, 0.38, 1], texture stone. Eave 4.6m, total 12.5m.

## Gaps

- Stone lower walls/stained shingles merged into one stone tone; belfry spire simplified

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.5 / 3.5 / 3.0 / 3.0 / 2.5, mean 3.10, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): nave shrunk to documented 30x50 ft inside outline, slim belfry with steep spire and louvered Gothic openings, stepped buttresses, timber posts/rails over stone infill to 9 ft with stained-shingle upper walls, great nine-panel altar window with mullions; proud Gothic openings, panelized walls, wall baseColorFactor; too-big kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
