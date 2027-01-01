---
nrhp_ref: '81000463'
name: Holdenville City Hall
state: oklahoma
county: hughes
city: Holdenville
address: 102 Creek St.
gers_id: 332e7a3c-d101-4a88-b85c-839195540101
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.40223922
lat: 35.08401855
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000463
sculpt: sculpt.py
anchor:
  lon: -96.40223922
  lat: 35.08401855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003d659016c21958c0f50eb743c38a41402e7f74a0bd1958c0eefa16e7b98a41402fb3be37bc1958c08815c9b2bb8a41409e7939ecbe1958c07f40b15fc18a414011c8258ebc1958c08a3e1f65c48a41407b473250be1958c02ee7ad15c88a41403d659016c21958c0f50eb743c38a4140
  bbox:
  - -96.4024712
  - 35.0837983
  - -96.4021129
  - 35.0842311
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000463 — Holdenville City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): dark glass, documented nine side bays, true pediment (pyramid removed), enlarged portico piers/sign panel, stone lintels/quoins, side bay pilasters, transverse joint articulating the 1951 rear addition in the merged footprint (identity/footprint held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1910 two-story Georgian-inspired red-brick city hall, stone quoins/belt/keystones, second-story pediment, first-floor entry portico CITY HALL balcony, front three bays side nine bays, metal cornice, 1951 rear fire addition. Photos front/side viewed. Footprint polygon is diagonal/merged-scale 661m2; modelled on its principal axes, identity_held.

## Match decision

Chosen GERS `332e7a3c-d101-4a88-b85c-839195540101` v2, score 36.9, dist 3.1 m,
area 661.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.1m']. score36.9 dist3.1 margin22.5 assumptive merged/diagonal footprint; margin 22.5 over next candidate score 14.4.
Anchor = footprint ring vertex-mean (-96.40223922, 35.08401855), never the NRHP point [-96.40210438899999, 35.083823367000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×42.0 m block on footprint axes (u at 198.2°, front at +v, centre offset 2.61,0.96), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): dark glass, documented nine side bays, true pediment (pyramid removed), enlarged portico piers/sign panel, stone lintels/quoins, side bay pilasters, transverse joint articulating the 1951 rear addition in the merged footprint (identity/footprint held unchanged).

Heights eave 8.6 m / total 9.4 m from story count, nomination dimensions and
photo proportion. Palette wall [0.5, 0.26, 0.21, 1], roof [0.38, 0.36, 0.34, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 81000463 Holdenville City Hall
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: diagonal/merged 661 m2 footprint modelled on principal axes; pedimented three-bay front with CITY HALL portico/balcony is small against a long nine-bay slab.
footprintProblem: merged
Critique: Two-story red-brick massing, stone quoins/belt/keystones coded, portico present, 1951 rear addition absorbed in footprint; identity assumptive score 36.9 at 3.1 m.
Regression/detail check: Windows regular; portico/balcony present, no spurious dormers/spire, lettering absent.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged/diagonal footprint and identity flag unchanged; pediment/portico/nine bays improved.
footprintProblem: merged
