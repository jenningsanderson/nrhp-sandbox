---
nrhp_ref: 08000313
name: Schade, Emma Petznick and Otto, House
state: north-dakota
county: Bowman
city: Bowman
address: 406 W. Divide
gers_id: 1b7508b0-5120-4515-abfc-dd7f65b71a31
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Window bands now
  regular/denser, but reassigned longer/narrower footprint identity remains unconfirmed by address (36.4m2
  point-in candidate rejected as garage-scale).
lon: -103.40124093333333
lat: 46.18410161666667
eave_height_m: 3.55
total_height_m: 5.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000313
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Window bands now
    regular/denser, but reassigned longer/narrower footprint identity remains unconfirmed by address (36.4m2
    point-in candidate rejected as garage-scale).
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.40124093333333
  lat: 46.18410161666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a112d731aed959c01cb1bbe58f174740a112d731aed959c08d3e8b4a8f1747409c89e942acd959c08d3e8b4a8f1747409c89e942acd959c01cb1bbe58f1747409c757c6aabd959c01cb1bbe58f1747409c757c6aabd959c098288c7791174740dd723ff1add959c098288c7791174740dd723ff1add959c0213aa9d4911747402fb319f1aed959c0213aa9d4911747402fb319f1aed959c098288c7791174740a6811fd5b0d959c098288c7791174740a6811fd5b0d959c01cb1bbe58f174740a112d731aed959c01cb1bbe58f174740
  bbox:
  - -103.401418
  - 46.1840604
  - -103.4010874
  - 46.1841379
publishable: false
---

# 08000313 — Schade, Emma Petznick and Otto, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Section 7 + photographs bound in Text PDF read/viewed; Photos PDF not digitized (placeholder returned 2026-12-30). Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

explicit rejection + reassignment by size/address-side convergence, flagged. Chosen GERS `1b7508b0-5120-4515-abfc-dd7f65b71a31` v3,
160.8 m², score 29.4, 10.6 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-103.40124093333333, 46.18410161666667), never the NRHP point.
Held-candidate: identity/footprint reassigned: top candidate 668724a0 (36.4m2 point-in) rejected as garage/shed-scale; chosen 1b7508b0 (160.8m2, 10.6m, north side of W. Divide) is longer/narrower than documented plan; pending independent judge

## Model / stages

1 main block, south porch, north bay, west chimney bay, low gables; 2 porch enclosure windows, east entry, window rhythm; 3 two-tone siding, concrete porch pillars/knee wall, stepped chimney, brackets. Rendered vs nomination photos.

## Stage-5 fix round (2026-12-30)

Regular long sash runs added/completed on the south main wall and north elevation (porch rhythm kept, no overlapping windows). Reassigned-footprint identity/plan trap remains as judged; rendered vs Text-PDF exterior photos and stage-3. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
