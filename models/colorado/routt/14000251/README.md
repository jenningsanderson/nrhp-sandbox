---
nrhp_ref: 14000251
name: Antlers Cafe and Bar
state: colorado
county: routt
city: Yampa
address: 40 & 46 Moffat Ave.
gers_id: 3656483c-e5ba-460f-b02d-952b18ca03ec
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.908558075
lat: 40.1501909
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000251
sculpt: sculpt.py
anchor:
  lon: -106.908558075
  lat: 40.1501909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001D0E017624BA5AC0F4588EEB3A13444093AB58FC26BA5AC094AC79443B1344405118EF2227BA5AC05ACE4AFF3713444047D2C9AD24BA5AC0677C04A3371344401D0E017624BA5AC0F4588EEB3A134440
  bbox:
  - -106.9086387
  - 40.1501354
  - -106.9084754
  - 40.1502462
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000251 — Antlers Cafe and Bar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read; Photos PDF explicitly not digitized (text-only): c.1903/04 one-story wood-frame false-front cafe/bar, clapboard, stone foundation, tin front-gable roof, main section 23x57ft (80x23ft overall with additions), shed-roof historic additions, metal chimneys/vents, faces north to Moffat Ave.

## Match decision

name-convergence: score25 exact name-sim1.00 Antlers Cafe and Bar, dist188m from NRHP point (point rejected as lot/road point); 145m2/13.2x11.1m vs main 122m2 — plausible main+addition. Flagged identity-by-name.
Chosen GERS `3656483c-e5ba-460f-b02d-952b18ca03ec` v1, score 25.0, dist 187.9 m,
area 145 m², margin 25.0, sources OpenStreetMap, Overture height None, name 'Antlers Cafe and Bar', evidence ["name-sim 1.00 'Antlers Cafe and Bar'"].
Anchor = footprint ring vertex-mean (-106.908558075, 40.1501909), never the NRHP point [-106.90814921999998, 40.14846283400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.2×11.1 m block (u at -5.1°, front +v), falsefront roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 5.6 m — one-story false-front text proportion.
Gaps/inference: irregular additions simplified to footprint rectangle; false front on +v. Mapillary not used.

## Judge reviews

# Independent judge — 14000251 Antlers Cafe and Bar (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/3 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: irregular main-plus-shed-additions plan squared into one block; false front reads at rear in render and storefront rhythm is generic vs text
footprintProblem: unverified-identity — name-only match 188m from NRHP point
