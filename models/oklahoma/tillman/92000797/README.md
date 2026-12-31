---
nrhp_ref: '92000797'
name: Humphreys Drugstore Building
state: oklahoma
county: tillman
city: Grandfield
address: 106 E. 2nd St.
gers_id: 8a10ea4c-ee22-4cbd-9053-69225fc03d72
overture_version: 1
status: finished
held_reason: null
lon: -98.68297477
lat: 34.23104925
eave_height_m: 5.2
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000797.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000797.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000797
sculpt: sculpt.py
anchor:
  lon: -98.68297477
  lat: 34.23104925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e547c32b5ab58c0481d7810961d41400e20329bb6ab58c04218891a961d41406d116278b6ab58c0aa6ba3f08f1d4140a9184229b5ab58c0a466b4fa8f1d41400e547c32b5ab58c0481d7810961d4140
  bbox:
  - -98.6830204
  - 34.2309552
  - -98.6829322
  - 34.2311433
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 92000797 — Humphreys Drugstore Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1914 one-story 25ft buff-brick Early Commercial drugstore, recessed entry pair wood doors sidelights, two display windows, five DRUGS transoms (lettering not modelled), flat wood canopy, prism-glass clerestory, raised brick sign panel, corbelled red/buff row, plain cornice capped pilasters. Photos viewed.

## Match decision

Chosen GERS `8a10ea4c-ee22-4cbd-9053-69225fc03d72` v1, score 54.6, dist 5.2 m,
area 157.7 m², sources ['OpenStreetMap'], evidence ['dist 5.2m', "name-sim 0.79 'HUMPHREYS DRUG STORE'"]. REJECT point-in Winchell Insurance footprint; choose named HUMPHREYS DRUG STORE score54.6 dist5.2 area158 (25ft front); margin -35.4 over next candidate score 90.0.
Anchor = footprint ring vertex-mean (-98.68297477, 34.23104925), never the NRHP point [-98.68307470099995, 34.23109356900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.9×20.9 m block on footprint axes (u at 181.6°, front at +v, centre offset -0.04,-0.07), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

Heights eave 5.2 m / total 5.7 m from story count, nomination dimensions and
photo proportion. Palette wall [0.72, 0.6, 0.44, 1], roof [0.45, 0.43, 0.4, 1], accent [0.25, 0.3, 0.32, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 92000797 Humphreys Drugstore Building
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: prism-glass clerestory, five DRUGS transoms and corbelled row are thin; long side wall blank (correctly plain but featureless in render).
footprintProblem: none
Critique: Named 25 ft footprint chosen over point-in trap (54.6, 5.2 m); one-story buff-brick storefront, recessed entry, display windows, flat canopy, raised sign panel and capped pilasters match photos.
Regression/detail check: Storefront rhythm regular; canopy/sign panel present, lettering absent, no spurious dormers.
