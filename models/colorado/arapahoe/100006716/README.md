---
nrhp_ref: 100006716
name: Englewood I.O.O.F. Lodge No. 138 Building
state: colorado
county: arapahoe
city: Englewood
address: 3421, 3425 and 3427 South Broadway
gers_id: 85f7e273-5ad4-4673-8c02-ee157cd63d9c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.98803218
lat: 39.65452536
eave_height_m: 9.4
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006716
sculpt: sculpt.py
anchor:
  lon: -104.98803218
  lat: 39.65452536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000C899266C3F3F5AC0B94CF2C8C4D343408ADC1D63383F5AC0FB0D6EC6C4D34340F51C4762383F5AC08D8D8A49C9D343401D31C4FB3B3F5AC0224D614AC9D3434033DA4F6B3F3F5AC04CCC0E4CC9D34340C899266C3F3F5AC0B94CF2C8C4D34340
  bbox:
  - -104.988246
  - 39.6544426
  - -104.9878164
  - 39.6545806
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 1.9
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 1.5
  - 1.0
  - 1.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006716 — Englewood I.O.O.F. Lodge No. 138 Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (none digitized (both PDFs placeholder))

NO digitized evidence: Text and Photos PDFs both placeholder/not digitized. Form inferred only from footprint 563m2 36.8x15.2m, Overture height 9.45m, South Broadway commercial lodge address — three-story flat-roof brick commercial block assumed, NOT documented.

## Match decision

score90 point-in-footprint margin54; adjacent 546m2 duplicate rejected.
Chosen GERS `85f7e273-5ad4-4673-8c02-ee157cd63d9c` v1, score 90.0, dist 0.0 m,
area 563 m², margin 53.8, sources OpenStreetMap, Overture height 9.4488, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.98803218, 39.65452536), never the NRHP point [-104.98798049699997, 39.654476557000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.8×15.2 m block (u at -0.1°, front +v), flat roof, 3 stories.
2. Openings/features: 6 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 9.4 m / total 9.9 m — Overture height 9.4488m used as eave; total parapet +0.5.
Gaps/inference: ALL form/material/bays inferred, unverified — judge must treat as placeholder-grade. Mapillary not used.

## Judge reviews

# Independent judge — 100006716 Englewood I.O.O.F. Lodge No. 138 Building (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (not-digitized — Text and Photos PDFs both placeholder); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1.5/1.5/1/1.5/4 = 1.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: no digitized evidence: three-story flat-roof brick block, bays and materials are inferred placeholder, not documented form
footprintProblem: none — footprint point-in, form unverified
