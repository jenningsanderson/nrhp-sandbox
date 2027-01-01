---
nrhp_ref: 00000739
name: Como School
state: colorado
county: park
city: Como
address: Spruce St.
gers_id: 5657c37e-f389-4ada-b6fd-c036a8a27663
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.896762375
lat: 39.31666145
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000739
sculpt: sculpt.py
anchor:
  lon: -105.896762375
  lat: 39.31666145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009604A8A965795AC0CBCA40AF89A84340D883A4AA64795AC05C07623486A84340C7BF2A7263795AC09DDC4A0A87A8434050A0997164795AC00CA029858AA843409604A8A965795AC0CBCA40AF89A84340
  bbox:
  - -105.89683
  - 39.3165956
  - -105.8966947
  - 39.3167273
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000739 — Como School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1883 one-story frame hipped wood-shingle school central projecting pavilion pediment pilasters open belltower bell pyramidal finial, clapboard frieze corner pilasters stone foundation, tall 2/2 windows hood molds, double doors.

## Match decision

weak nearest score6 dist34m 90m2/12.9x7m; alternatives farther, size/form school convergence flagged assumptive.
Chosen GERS `5657c37e-f389-4ada-b6fd-c036a8a27663` v1, score 6.0, dist 34.0 m,
area 90 m², margin 6.0, sources OpenStreetMap, Overture height None, name None, evidence [].
Anchor = footprint ring vertex-mean (-105.896762375, 39.31666145), never the NRHP point [-105.89713197899994, 39.316899489000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×7.0 m block (u at -65.9°, front +v), hip roof, 1 story.
2. Openings/features: 5 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 6.0 m — one-story+belltower form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 00000739 Como School (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3.5/2.5/3.5/3 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: open belltower with bell/finial shrunk to roof token; central pedimented pavilion with pilasters weak, tall windows present but hood molds absent
footprintProblem: unverified-identity — weak match 34m away
