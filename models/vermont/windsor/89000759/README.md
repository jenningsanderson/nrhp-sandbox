---
nrhp_ref: '89000759'
name: Daman, Rev. George, House
state: vermont
county: Windsor
city: Woodstock
address: Wyman Ln.
gers_id: 1762d49e-f2ed-40bd-bca3-9d5c55763101
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Shallow I-house
  partitioned, rear-corner and ell chimneys, pedimented entrance porch, foundation and corner boards added,
  no regression; still held: gable-on-hip roofs overlap in messy triangles, chimneys oversized, merged
  assumptive footprint.'
lon: -72.55709791
lat: 43.60779941
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000759
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Shallow I-house
    partitioned, rear-corner and ell chimneys, pedimented entrance porch, foundation and corner boards
    added, no regression; still held: gable-on-hip roofs overlap in messy triangles, chimneys oversized,
    merged assumptive footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive-flagged reassignment, coords exact; footprint 14.5x22.9m merges main+ell,
  modelled sub-blocks, flagged
sculpt: sculpt.py
anchor:
  lon: -72.55709791
  lat: 43.60779941
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000080684183a82352c016b94cf2c8cd4540289f7994a52352c099976835c9cd454070aaffbda52352c0d3d1bbc2cccd454076c6f7c5a52352c01a7e816acdcd454064b72ae4a52352c013b5d9fdcfcd4540bb80f2d2a82352c0bf5a5ab2cfcd4540c78ad0bea82352c0eab12d03cecd454044f1cfb1a82352c0fc7e7be8cccd4540807f4a95a82352c004763579cacd45408ca03193a82352c09e0ce94bcacd454080684183a82352c016b94cf2c8cd4540
  bbox:
  - -72.5571792
  - 43.6076949
  - -72.5569812
  - 43.6079099
publishable: false
---

# 89000759 — Daman, Rev. George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.4/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1782-83 transitional Georgian/Federal I-house rear ell, five-by-one-bay two-story timber main block, granite-faced concrete foundation (Section 7).
- Asphalt gable-on-hip main roof, gable vents, two large brick chimneys rear corners; ell similar taller chimney east ridge, clapboard corner boards.
- Ornate front entrance, pedimented entrance porch in 1900 photo. Photos viewed.

## Match decision

reassigned from Overture extract at corrected coords 43.60781,-72.557101: 1762d49e centroid matches; NRHP point/polygon c.500m off, candidates were village houses. Chosen 1762d49e-f2ed-40bd-bca3-9d5c55763101 score 0.0, dist Nonem,
area 330.8m2, Overture height 8.6, name None,
evidence ['reassigned from Overture extract at corrected coordinates; NRHP point erroneous']. Anchor = footprint ring vertex-mean
(-72.55709791, 43.60779941), never the NRHP point [-72.56110309957572, 43.60809826510452].
Footprint problem: assumptive-flagged reassignment, coords exact; footprint 14.5x22.9m merges main+ell, modelled sub-blocks, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/hip-gable 9.6m; Overture height 8.6m.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Shallow five-by-one-bay I-house partitioned from the merged square block (front shallow volume with gable-on-hip roof overlay, rear ell narrower and in trim partition), floating chimneys replaced by large brick stacks at the rear corners plus the taller ell chimney, pedimented entrance porch built over the slab with columns and fanlight, granite foundation band and corner boards.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
