---
nrhp_ref: '88001385'
name: Dustin Agricultural Building
state: oklahoma
county: hughes
city: Dustin
address: Rutherford and Fourth Sts.
gers_id: 90e7915a-a9d2-46e2-b632-82c9e7a0b4e8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.0294275
lat: 35.2695535
eave_height_m: 4.8
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001385
sculpt: sculpt.py
anchor:
  lon: -96.0294275
  lat: 35.2695535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f7cdfdd5e30158c03e92921e86a24140f7cdfdd5e30158c07973b8567ba241403a3fc571e00158c07973b8567ba241403a3fc571e00158c03e92921e86a24140f7cdfdd5e30158c03e92921e86a24140
  bbox:
  - -96.029531
  - 35.269389
  - -96.029324
  - 35.269718
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001385 — Dustin Agricultural Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): documented 64x77 ft core articulated in the merged footprint (raised parapet, pilasters/joints, lower end caps), flat-arch main entry, vehicle-entry lintels, side porches on columns, cut-stone sills/lintels (too-big footprint held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1936 WPA single-story rectangular native-sandstone agricultural building (nomination 64x77ft), flat roof parapets, vehicle-size entries, south flat-arch main entry, side entries flat porches on braces, wood-filled windows cut-stone sills/lintels. Photos viewed. Footprint 36m long vs nomination 23.5m: merged/too-long, identity_held.

## Match decision

Chosen GERS `90e7915a-a9d2-46e2-b632-82c9e7a0b4e8` v4, score 39.5, dist 0.5 m,
area 684.2 m², sources ['Microsoft ML Buildings'], evidence ['dist 0.5m']. score39.5 dist0.5 but footprint too-long vs nomination dims; margin 14.3 over next candidate score 25.2.
Anchor = footprint ring vertex-mean (-96.02942750, 35.26955350), never the NRHP point [-96.02953667799994, 35.269693106000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.4×18.8 m block on footprint axes (u at 270.0°, front at +v, centre offset 0.0,-0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): documented 64x77 ft core articulated in the merged footprint (raised parapet, pilasters/joints, lower end caps), flat-arch main entry, vehicle-entry lintels, side porches on columns, cut-stone sills/lintels (too-big footprint held unchanged).

Heights eave 4.8 m / total 5.4 m from story count, nomination dimensions and
photo proportion. Palette wall [0.58, 0.48, 0.38, 1], roof [0.42, 0.4, 0.38, 1], accent [0.3, 0.27, 0.23, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 88001385 Dustin Agricultural Building
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: footprint 36 m long vs nomination 64x77 ft (23.5 m): merged/too-long, model is an elongated flat slab.
footprintProblem: too-big
Critique: Single-story native-sandstone massing, flat parapet roof, vehicle entries and wood-filled windows coded; south flat-arch entry and side porches on braces barely read, stone palette coded.
Regression/detail check: Openings sparse but regular; no spurious dormers/chimney.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: too-big/merged footprint unchanged; documented core articulated but overall length still exceeds nomination.
footprintProblem: too-big
