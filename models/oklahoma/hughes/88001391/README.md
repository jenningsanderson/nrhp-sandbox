---
nrhp_ref: '88001391'
name: Wetumka Cemetery Pavilion and Fence
state: oklahoma
county: hughes
city: Wetumka
address: E of Wetumka
gers_id: da63f0ce-844b-4c31-8100-2fe459c64f1f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.2087701
lat: 35.23709638
eave_height_m: 4.2
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001391
sculpt: sculpt.py
anchor:
  lon: -96.2087701
  lat: 35.23709638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a4ad9d85b0d58c0ea132f055a9e4140410b09185d0d58c0b48aa3175a9e414071a6ae215d0d58c0562c7e53589e4140b9e57ee25b0d58c02075e041589e41408a4ad9d85b0d58c0ea132f055a9e4140
  bbox:
  - -96.2088093
  - 35.2370684
  - -96.2087309
  - 35.2371244
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001391 — Wetumka Cemetery Pavilion and Fence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): stepped front parapet tiers, projecting double-door surround/dark doors, framed dark sash front/sides, stone bands, documented circular rear watertower added (fence unmodelled); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1935-36 WPA cemetery pavilion 20x23ft undressed uncoursed native sandstone, flat roof parapet stepped front, double doorway, symmetric wood-sash windows; circular stone watertower 15ft tall immediately rear, 845ft stone fence west (fence/tower are structures, tower modelled as rear cylinder, fence not modelled). Photos fence/front/side viewed.

## Match decision

Chosen GERS `da63f0ce-844b-4c31-8100-2fe459c64f1f` v2, score 30.0, dist 127.5 m,
area 41.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint']. polygon-overlap 1.00 score30 area41 exactly nomination 43m2; dist127m is to cemetery/fence point, size+overlap convergence; margin 25.8 over next candidate score 4.2.
Anchor = footprint ring vertex-mean (-96.20877010, 35.23709638), never the NRHP point [-96.21020348299996, 35.23694393266671].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.0×6.9 m block on footprint axes (u at 88.2°, front at +v, centre offset 0.0,-0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): stepped front parapet tiers, projecting double-door surround/dark doors, framed dark sash front/sides, stone bands, documented circular rear watertower added (fence unmodelled).

Heights eave 4.2 m / total 4.7 m from story count, nomination dimensions and
photo proportion. Palette wall [0.5, 0.42, 0.33, 1], roof [0.4, 0.38, 0.35, 1], accent [0.28, 0.25, 0.22, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 88001391 Wetumka Cemetery Pavilion and Fence
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2/2/3/4 = 2.70
Verdict: HELD
Largest discrepancy: stepped front parapet, double doorway and symmetric sash windows absent in render—plain box with one window; rear circular watertower cylinder not visible.
footprintProblem: none
Critique: Footprint area 41 m2 matches 20x23 ft nomination with polygon overlap 1.00; native sandstone palette and flat parapet roof coded, fence correctly not modelled.
Regression/detail check: Single opening regular; no spurious dormers/spire, but silhouette detail missing.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: stepped parapet/double door/watertower now present; fence unmodelled, detail plain.
footprintProblem: none
