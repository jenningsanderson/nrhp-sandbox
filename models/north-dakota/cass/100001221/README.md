---
nrhp_ref: '100001221'
name: Anderson, George and Beth, House
state: north-dakota
county: Cass
city: Fargo
address: 1458 S. River Rd.
gers_id: bc25f230-3a8a-456e-a31d-434c691fd0aa
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Red cantilevered
  roofs/glass prow/deck added, but oversize flat red roof slab still dominates squat massing; river glass
  wall small.
lon: -96.78217321
lat: 46.85832965
eave_height_m: 4.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001221
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Red cantilevered
    roofs/glass prow/deck added, but oversize flat red roof slab still dominates squat massing; river
    glass wall small.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -96.78217321
  lat: 46.85832965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002e98ae160e3258c02d776682e16d4740045b80110f3258c0aac65c63e16d47401abff04a123258c0c51ad3b8dc6d47405de2c803113258c0c0ed0912db6d4740216ef36b103258c07e40fbecdb6d4740938b31b00e3258c0671e0ab0d96d47400505943c0d3258c013d2bfc9db6d47405e02a6c20e3258c07d96e7c1dd6d47401199a8940d3258c0f93bca77df6d4740e1b54b1b0e3258c0bd659824e06d47402e98ae160e3258c02d776682e16d4740
  bbox:
  - -96.7823665
  - 46.8582058
  - -96.7820579
  - 46.8584445
publishable: false
---

# 100001221 — Anderson, George and Beth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

L-shaped bi-level modern house, light-red smooth Norman brick horizontal courses, overhanging cantilevered flat roofs, clerestory windows, 76ft solid brick NW wall, large glass to deck/river, prow-like pointed living level; Section 7 + aerial/plan photos viewed.

Chosen GERS `bc25f230-3a8a-456e-a31d-434c691fd0aa` v2, area 308.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in named footprint, score 107.5. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.78217321, 46.85832965), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 5.4m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.8: "Glass prow/deck/river wall and red cantilevered roofs absent; model is a squat dark-roof slab with sparse X windows." Stage-5 fix in `sculpt.py` `refine()`: glass prow and river glass wall with mullions, deck with rail/columns, clerestory band, and red cantilevered roof planes (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
