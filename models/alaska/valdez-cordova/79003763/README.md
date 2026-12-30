---
nrhp_ref: '79003763'
name: Chitina Tin Shop
state: alaska
county: Valdez-Cordova
city: Chitina
address: Main St.
gers_id: d80cd0ff-4f2d-4e4d-8db1-3f407c82c4ab
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -144.44174403333332
lat: 61.51678233333333
eave_height_m: 7.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003763
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -144.44174403333332
  lat: 61.51678233333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000da1ce736210e62c06e14596b28c24e406b943f29240e62c0c817a36428c24e4076b52627240e62c0ff7e8c1425c24e40fab083ef220e62c0bdbd101725c24e40305118ef220e62c065a6594524c24e401cde6234210e62c04d648b4924c24e40da1ce736210e62c06e14596b28c24e40
  bbox:
  - -144.4419142
  - 61.5167319
  - -144.4415533
  - 61.5168585
publishable: false
---

# 79003763 - Chitina Tin Shop

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'tall 2 story (17 x 33 ft) narrow false front frame building, rough cut siding; extended 15 ft back, galvanized metal roof'
- 'first floor workshop 12ft ceiling, upstairs living quarters'; large front windows/doors
- Photo: narrow false-front two-story shop, big ground windows, diagonal-board door, sagging side wall

## Match decision

247m2 Uncle Toms Tavern footprint merges tin shop+neighbors; documented 17x48ft shop modeled inside footprint, identity assumptive
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: narrow tall two-story false-front shop, shed/metal roof to rear.
2. Openings: large workshop windows, board door, upstairs front window.
3. Materials: rough weathered siding, galvanized roof, false-front parapet.

5. Judge fix (stage 5): long-side windows blanked/reduced to photo evidence (small upper near front + small lower rear on photo side only, other side and rear blank), diagonal-board door differentiated with stepped diagonal brace, stacked large front windows and upper paired window kept, stovepipe added; too-big merged footprint flag kept. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.55, 0.47, 0.38, 1], roof [0.52, 0.52, 0.5, 1], accent [0.16, 0.15, 0.14, 1], texture siding. Eave 7.0m, total 8.6m.

## Gaps

- Footprint too-big/merged; shop placed centered in footprint, exact position assumptive

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.90. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-big`.
