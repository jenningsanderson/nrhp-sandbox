---
nrhp_ref: '88001388'
name: Moss School Gymnasium
state: oklahoma
county: hughes
city: Holdenville
address: Off the intersection of US 270 and US 75
gers_id: 69420b32-3116-4391-a803-d6a02395aad7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; assumptive identity_held nearest
  score29.8 dist10.2 area840 too-long
lon: -96.23056827
lat: 35.07195107
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001388
sculpt: sculpt.py
anchor:
  lon: -96.23056827
  lat: 35.07195107
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c6e63e94c30e58c0ee1120f939894140c6e63e94c30e58c08f62cad12d894140a4a99eccbf0e58c08f62cad12d894140a4a99eccbf0e58c0d7e9f64839894140b50e5883c10e58c0d7e9f64839894140b50e5883c10e58c0ee1120f939894140c6e63e94c30e58c0ee1120f939894140
  bbox:
  - -96.2306872
  - 35.0717108
  - -96.2304565
  - 35.0720817
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; assumptive identity_held nearest
    score29.8 dist10.2 area840 too-long
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001388 — Moss School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): documented 88 ft gym core articulated in merged length (joints/pilasters/ridge cap, lower lean-to caps), cut-stone sills/lintels, masonry bands, enlarged entry porch (merged/identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1936 WPA single-story sandstone gym 88x69ft, crude uncoursed masonry, composition-shingle gabled roof, recessed entry small porch, small sash windows under eaves cut-stone sills, concrete-block lean-tos both ends. Photo front viewed. Footprint 41m long vs 26.8m nomination: merged with attached school mass, identity_held.

## Match decision

Chosen GERS `69420b32-3116-4391-a803-d6a02395aad7` v4, score 29.8, dist 10.2 m,
area 839.6 m², sources ['Microsoft ML Buildings'], evidence ['dist 10.2m']. assumptive identity_held nearest score29.8 dist10.2 area840 too-long; margin 8.5 over next candidate score 21.3.
Anchor = footprint ring vertex-mean (-96.23056827, 35.07195107), never the NRHP point [-96.23034491499999, 35.07191156600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.0×21.1 m block on footprint axes (u at 269.9°, front at +v, centre offset 6.06,-0.32), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): documented 88 ft gym core articulated in merged length (joints/pilasters/ridge cap, lower lean-to caps), cut-stone sills/lintels, masonry bands, enlarged entry porch (merged/identity held unchanged).

Heights eave 5.6 m / total 8.6 m from story count, nomination dimensions and
photo proportion. Palette wall [0.55, 0.46, 0.36, 1], roof [0.62, 0.6, 0.56, 1], accent [0.32, 0.29, 0.25, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 88001388 Moss School Gymnasium
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: footprint 41 m long vs 88x69 ft nomination (26.8 m), merged with attached school; identity_held assumptive nearest.
footprintProblem: merged
Critique: Gabled composition-shingle roof, long sandstone gym massing, small sash windows under eaves and recessed entry porch present; concrete-block lean-tos and crude masonry texture weak.
Regression/detail check: Windows regular under eaves; no spurious dormers/chimney.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged footprint/identity_held unchanged; documented gym core articulated within over-long outline.
footprintProblem: merged
