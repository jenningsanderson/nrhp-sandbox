---
nrhp_ref: '86002754'
name: Abell, Robert, Round Barn
state: north-dakota
county: Logan
city: Burnstad
address: ND 38
gers_id: f4795e73-4bc1-435d-8a64-55b79151602a
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Round form/conical
  roof match photo, but documented 60ft circle sits on 72.4m2 rectangular fragment footprint; footprint
  fit fails regardless.
lon: -99.47525025
lat: 46.376267999999996
eave_height_m: 3.15
total_height_m: 6.68
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002754
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Round form/conical
    roof match photo, but documented 60ft circle sits on 72.4m2 rectangular fragment footprint; footprint
    fit fails regardless.
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -99.47525025
  lat: 46.376267999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000356090f469de58c0556af6402b3047401cea77616bde58c0d28bdafd2a304740115663096bde58c0b01d8cd827304740118aada069de58c033fca71b28304740356090f469de58c0556af6402b304740
  bbox:
  - -99.475304
  - 46.376216
  - -99.475197
  - 46.37632
publishable: false
---

# 86002754 — Abell, Robert, Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Section 7 + Photos (1986, view to south) read/viewed. Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

assumptive/fragment: nearest footprint 0.4m at NRHP point, score 39.6, farmstead cluster; no round footprint in Overture. Chosen GERS `f4795e73-4bc1-435d-8a64-55b79151602a` v4,
72.4 m², score 39.6, 0.4 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-99.47525025, 46.376267999999996), never the NRHP point.
Held-candidate: footprint fragment: 72.4m2 rectangular ML piece vs documented 60ft-diameter circle (263m2); documented circle modelled at fragment anchor; pending independent judge

## Model / stages

1 18.3m diameter round wall + truncated conical shingle roof; 2 south opening, small door, small windows; 3 eave plate/sill rings, door surround. Rendered vs 1986 photo.

## Stage-5 fix round (2026-12-30)

Walls/roof darkened to weathered siding with horizontal bent-board rings. Documented 60 ft circle kept; rectangular ML-fragment footprint-fit trap remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
