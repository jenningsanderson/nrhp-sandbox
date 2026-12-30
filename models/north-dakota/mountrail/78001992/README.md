---
nrhp_ref: '78001992'
name: Mountrail County Courthouse
state: north-dakota
county: Mountrail
city: Stanley
address: N. Main St.
gers_id: 6d37d2ca-2472-45bf-8dca-7d1043feb4c0
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick and Doric
  portico improved, but octagonal dome remains sunken/tiny behind parapet vs photos; merged 3312 m2 footprint
  fails fit.
lon: -102.39166251914894
lat: 48.32118150851064
eave_height_m: 11.4
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001992
  photos_digitized: true
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick and Doric
    portico improved, but octagonal dome remains sunken/tiny behind parapet vs photos; merged 3312 m2
    footprint fails fit.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.39166251914894
  lat: 48.32118150851064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000030000000f81c588e109959c05eda70581a29484022fe614b0f9959c0b1d8cb5b1a294840811da44c0f9959c0578dcaf21a29484016c90d750e9959c016cc4ef51a2948402e0bdc700e9959c05ffa4d1718294840705cc64d0d9959c01d39d21918294840db9cef4c0d9959c0003acc97172948409b5775560b9959c07db7d49c1729484065b7e0560b9959c09ab6da1e18294840d78c672b0a9959c0eeb4352218294840bf4a992f0a9959c0a58636001b29484031ef71a6099959c0ce05e4011b2948404e4d38aa099959c08c80af8d1d294840dda85f330a9959c06201028c1d294840c56691370a9959c0e94e66722029484053910a630b9959c096500b6f20294840e850e1630b9959c0e9d89cde20294840f3f5c65a0d9959c06c5b94d9202948405e36f0590d9959c019d3026a202948401ce5057d0e9959c05b947e67202948403427d4780e9959c0d3461a811d294840d41bff4f0f9959c0a9c76c7f1d294840fe9aac510f9959c073524e6a1e29484033219c05109959c04ad3a0681e294840c8e07206109959c0c63604221f2948409e190e95109959c09db756201f294840bc77d498109959c05a3222ac2129484003df7e0a119959c0c5724bab21294840743ba011119959c0bde5eac726294840ca993798179959c01cee23b72629484041fb4795179959c0116047d224294840c40776fc179959c07ca070d12429484006c9f1f9179959c0120a5bfd2229484063aeb1f01a9959c0d64dcef522294840bdb1fbe91a9959c085611b4c1e294840637d03931b9959c05ce26d4a1e2948405140248d1b9959c09968eb3b1a294840ab741ce41a9959c0c3e7983d1a294840cfd7d1dd1a9959c036f7a11c16294840fb230c03169959c0ef303729162948403ce58700169959c02bf3fba314294840a91a18d4129959c0fb6e5fac1429484068d201a4119959c014b7651b132948408764123f109959c00d0863fa1429484098874cf9109959c0664d2cf015294840eb85a7fc109959c0d06d783018294840a41efd8a109959c0652d4f3118294840f81c588e109959c05eda70581a294840
  bbox:
  - -102.392308
  - 48.3208956
  - -102.391214
  - 48.321496
publishable: false
---

# 78001992 — Mountrail County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Mountrail County Courthouse (1914 Buechner & Orth), N Main St, Stanley.
Section 7 + Photos viewed: 2-story brick, octagonal galvanized-iron dome with
grille apertures, hooded oculi cardinal points, finial; raised basement Hebron
iron-spot brown brick, upper gray brick, Kettle River stone trim base/water
table/sills/lintels/pilaster caps, glass-block windows ex-1/1 sash, stone/brick
panels between floors; giant portico pair Doric stone columns coupled brick
columns, frieze legend (not lettered), dentiled modillioned cornice pediment
backed shaped gable antefix; gabled pavilions centred remaining elevations,
cornice continues parapet roof; front facade from SE in photo, rear/side NW
with tall chimney. W merged addition in footprint not modelled.

Chosen GERS `6d37d2ca-2472-45bf-8dca-7d1043feb4c0` v2, score 105.8, 0.0m from
NRHP point, 3311.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in + name Mountrail Clerk-District Court, but merged/oversize; pavilion plan E core matches Buechner & Orth courthouse, dome centre inferred.
Anchor = footprint ring vertex-mean (-102.39166251914894, 48.32118150851064), never the NRHP point.
Status: held pending judge; held: merged footprint: point-in 3312m2 complex includes W addition fabric to x=-48; historic courthouse core modelled at E portion (x 2..33), W addition not modelled, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.4m, total 17.8m. Raised basement+2 stories cornice 11.4m/dome finial 17.8m from 1977 photos; Overture height 6.62m mean of merged complex.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

grey-brown brick + wall factor, raised octagonal dome (drum+cone+oculi/grilles/finial), projected giant Doric portico with entablature/pediment, S/N pavilion gables; merged-footprint caveat unchanged.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
