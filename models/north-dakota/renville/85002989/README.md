---
nrhp_ref: '85002989'
name: Renville County Courthouse
state: north-dakota
county: Renville
city: Mohall
address: Main St.
gers_id: 8327d82f-8e2f-4a24-a80f-fc5e30ce1cb7
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Window grid denser,
  but documented L-plan still reads as rectangle with blank north boxes; identity assumptive (8.5m, score
  31.5).
lon: -101.50916285
lat: 48.763969949999996
eave_height_m: 8.6
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002989
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Window grid denser,
    but documented L-plan still reads as rectangle with blank north boxes; identity assumptive (8.5m,
    score 31.5).
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -101.50916285
  lat: 48.763969949999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b52792f9916059c0b6f292ffc9614840e44636fc936059c0b6f292ffc9614840e44636fc936059c0c8cd154acb614840b4a8f4b8946059c0c8cd154acb614840b4a8f4b8946059c03356f6b8ca614840b4493437956059c03356f6b8ca614840b4493437956059c0b6f292ffc9614840ab048bc3996059c0b6f292ffc9614840ab048bc3996059c045eff906cb6148402e3c2f159b6059c045eff906cb6148402e3c2f159b6059c0ad286f91c5614840b52792f9916059c0ad286f91c5614840b52792f9916059c0b6f292ffc9614840
  bbox:
  - -101.5094655
  - 48.7638418
  - -101.5089096
  - 48.7640164
publishable: false
---

# 85002989 — Renville County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Nomination description + Photos (from southwest, 1985) read/viewed. Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

assumptive nearest <=25m (8.5m), flagged; only large L-plan building at Main St point. Chosen GERS `8327d82f-8e2f-4a24-a80f-fc5e30ce1cb7` v2,
655.1 m², score 31.5, 8.5 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-101.50916285, 48.763969949999996), never the NRHP point.
Held-candidate: identity assumptive: score 31.5 below 34, nearest footprint 8.5m with L-plan/size convergence on Main St; pending independent judge

## Model / stages

1 L-plan block + north extensions, flat roof, sandstone parapet, rounded corners; 2 four-pillar south entrance, fins, window rhythm; 3 dark string courses, frieze name board, steps, chimney. Rendered vs 1985 photo.

## Stage-5 fix round (2026-12-30)

South window grid densified with intermediate regular bays; north L-wing extensions given roof caps, sandstone parapets and regular openings so the L-plan reads from the opposite view; brick darkened. Assumptive identity remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
