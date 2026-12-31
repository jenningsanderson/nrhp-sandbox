---
nrhp_ref: '88001390'
name: Wetumka Armory
state: oklahoma
county: hughes
city: Wetumka
address: St. Louis and Wetumka Sts.
gers_id: aa2a84f5-1171-40d6-9044-c62c38718002
overture_version: 4
status: finished
held_reason: null
lon: -96.24383912
lat: 35.23583505
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001390
sculpt: sculpt.py
anchor:
  lon: -96.24383912
  lat: 35.23583505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d55526a1990f58c06a38c027319e4140ffd4d3a2990f58c030630ad6389e4140371ac05ba00f58c0dd64afd2389e414019bcf957a00f58c06310b3f2269e41401717a29e990f58c0b60e0ef6269e414040964fa0990f58c0b394d16d2e9e414017d522a2980f58c04754a86e2e9e4140e2348ea2980f58c0fff79628319e4140d55526a1990f58c06a38c027319e4140
  bbox:
  - -96.2441625
  - 35.2355636
  - -96.243691
  - 35.2361095
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001390 — Wetumka Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): flat slab lowered, true barrel roof/stepped arch ends, raised corner-tower caps, rusticated quoin stacks, front pediment, dark garage panels/sandstone lintels, dark casements; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1936 WPA single-story red-brick armory 198x117ft, central arched roof tower-like corner parapets, flat side sections, rusticated buff sandstone quoins/pilaster frames/wall tops/pediment, metal casements segmental-arch doorways, eight garage doors. Photos front/entrance/corner viewed.

## Match decision

Chosen GERS `aa2a84f5-1171-40d6-9044-c62c38718002` v4, score 90.0, dist 0.0 m,
area 2300.5 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in score90 area2300, dims converge 198ft length; margin 90.0 over next candidate score 0.0.
Anchor = footprint ring vertex-mean (-96.24383912, 35.23583505), never the NRHP point [-96.24411821599995, 35.235737243000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.7×43.2 m block on footprint axes (u at 270.7°, front at +v, centre offset -0.3,-8.1), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): flat slab lowered, true barrel roof/stepped arch ends, raised corner-tower caps, rusticated quoin stacks, front pediment, dark garage panels/sandstone lintels, dark casements.

Heights eave 7.0 m / total 10.2 m from story count, nomination dimensions and
photo proportion. Palette wall [0.52, 0.28, 0.22, 1], roof [0.38, 0.36, 0.34, 1], accent [0.72, 0.62, 0.48, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 88001390 Wetumka Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: central arched roof and tower-like corner parapets are flattened; rusticated sandstone quoins/pediment and eight garage doors do not read.
footprintProblem: none
Critique: Point-in footprint (90, 2300 m2) with 198 ft length converging; single-story red-brick armory, flat side sections, pilasters and segmental-arch doorways coded.
Regression/detail check: Openings regular where present; corner towers understated, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: barrel roof/corner towers/garage doors now read; sandstone rustication simplified.
footprintProblem: none
