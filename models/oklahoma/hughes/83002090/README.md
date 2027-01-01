---
nrhp_ref: '83002090'
name: Turner, John E., House
state: oklahoma
county: hughes
city: Holdenville
address: 401 E. 10th St.
gers_id: 2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; assumptive identity_held: nearest
  score29.7 dist10.3 area128 square plan fits house; larger NE candidate likely carriage
  house'
lon: -96.39512312
lat: 35.08313512
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002090
sculpt: sculpt.py
anchor:
  lon: -96.39512312
  lat: 35.08313512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fd1186014b1958c082a2c38da58a4140455156c2491958c06c58f89fa18a414076204663481958c0d003c4c9a28a4140f840e1a2491958c07b0d66b8a68a4140fd1186014b1958c082a2c38da58a4140
  bbox:
  - -96.395203
  - 35.0830574
  - -96.3950432
  - 35.0832129
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; assumptive identity_held:
    nearest score29.7 dist10.3 area128 square plan fits house; larger NE candidate
    likely carriage house'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002090 — Turner, John E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): flared bell-curve lower roof tier, deeper veranda with Tuscan columns/buff plinths on both documented elevations, rusticated foundation, dentil brackets, triple-window flanks, dormer mullions, ridge cresting (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1910-11 three-story square white clapboard house, bell-curve hipped red-tile roof ridge cresting, four double-window shingled dormers, corbelled brick chimney, broad dentil eaves, tile veranda east+north ten Tuscan columns buff-stone plinths pedimented front, 1/1 windows triple groups east, rusticated buff foundation. Carriage house separate, not modelled. Photos viewed.

## Match decision

Chosen GERS `2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4` v4, score 29.7, dist 10.3 m,
area 128.3 m², sources ['Microsoft ML Buildings'], evidence ['dist 10.3m']. assumptive identity_held: nearest score29.7 dist10.3 area128 square plan fits house; larger NE candidate likely carriage house; margin 14.8 over next candidate score 14.9.
Anchor = footprint ring vertex-mean (-96.39512312, 35.08313512), never the NRHP point [-96.39530537499996, 35.08313676100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×8.6 m block on footprint axes (u at 297.8°, front at +v, centre offset 0.0,-0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): flared bell-curve lower roof tier, deeper veranda with Tuscan columns/buff plinths on both documented elevations, rusticated foundation, dentil brackets, triple-window flanks, dormer mullions, ridge cresting (identity held unchanged).

Heights eave 7.2 m / total 11.0 m from story count, nomination dimensions and
photo proportion. Palette wall [0.88, 0.85, 0.78, 1], roof [0.55, 0.24, 0.16, 1], accent [0.45, 0.38, 0.3, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 83002090 Turner, John E., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest (29.7, 10.3 m, square plan) and bell-curve hipped red-tile roof reads as steep pyramid; tile veranda with ten Tuscan columns is a thin side porch.
footprintProblem: none
Critique: Three-story square massing, red-tile roof/dormers, corbelled chimney, dentil eaves and white clapboard palette coded; triple window groups and pedimented veranda underscaled.
Regression/detail check: Dormers/windows regular; cresting/chimney present in code, no spurious spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest unchanged; bell-curve roof/veranda improved, footprint fit caps verdict.
footprintProblem: none
