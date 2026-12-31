---
nrhp_ref: '80002927'
name: Sargent County Courthouse
state: north-dakota
county: Sargent
city: Forman
address: Off ND 32
gers_id: 95114ab2-cb6d-49be-89b4-2127b675b896
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Dome tower now clears
  parapet and pavilion columns read, but pediment/Doric order and corbel cornice remain only suggested
  vs photo.
lon: -97.63716792
lat: 46.1063289
eave_height_m: 9.6
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002927
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Dome tower now
    clears parapet and pavilion columns read, but pediment/Doric order and corbel cornice remain only
    suggested vs photo.
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.63716792
  lat: 46.1063289
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000d5e0c7e2c86858c08906cebe970d4740c36169e0c76858c01ec6a4bf970d4740f901fedfc76858c0304b3b35970d4740f9ed9007c76858c0c40a1236970d47404d2036a2c56858c0adc8433a970d4740e2df0ca3c56858c09b43adc4970d4740e3868494c46858c0598231c7970d47406c257497c46858c099db18969a0d4740dde05520c46858c02e9bef969a0d474007600322c46858c01553e9279c0d474030dfb023c46858c0684b0cb89d0d47408a833a9bc46858c03ecc5eb69d0d4740dd81959ec46858c0a8a4f386a00d4740dcda1dadc56858c0e9656f84a00d4740a73a89adc56858c0d7e0d80ea10d47407c879114c76858c0b4661a03a10d4740230e7e87c76858c0cba8e8fea00d47401760c4e3c76858c0cba8e8fea00d47404c0059e3c76858c0de2d7f74a00d4740bd9ef9e6c86858c0496ea873a00d4740931f4ce5c86858c09dd497a59d0d47408d8d8a49c96858c00915c1a49d0d4740c32d1f49c96858c0fd9a51989c0d4740da249a9bca6858c0d41ba4969c0d47400fc52e9bca6858c010689f7d9b0d474063224a20ca6858c0a527767e9b0d474099c2de1fca6858c0d5c5b7c19a0d4740c32d1f49c96858c069858ec29a0d4740c32d1f49c96858c0f2de628f9a0d4740c9bfe0e4c86858c0879e39909a0d4740d5e0c7e2c86858c08906cebe970d4740
  bbox:
  - -97.6373662
  - 46.106177
  - -97.6369706
  - 46.1064776
publishable: false
---

# 80002927 — Sargent County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Section 7 thematic sheet + Photos (front east, rear/side NW, 1980) read/viewed. Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

building certain: point-in-footprint + exact name match, score 115. Chosen GERS `95114ab2-cb6d-49be-89b4-2127b675b896` v3,
714.0 m², score 115.0, 0.0 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-97.63716792, 46.1063289), never the NRHP point.
No identity/footprint flag; status finished pending judge.

## Model / stages

1 massing/parapet/dome tower; 2 Doric pavilion, arched centre window, bay rhythm, tower windows; 3 brown basement, cornice/frieze, corbel panels, steps, chimney. Rendered vs 1980 photos; dome tower raised clear of parapet after first render.

## Stage-5 fix round (2026-12-30)

Octagonal dome tower raised/slimmed clear of the parapet with crown and ball finial; Doric centre pavilion projected further east with four columns and pediment. Rendered vs the 1980 east/northwest photos and stage-3; window rhythm unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
