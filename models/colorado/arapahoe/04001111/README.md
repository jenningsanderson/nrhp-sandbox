---
nrhp_ref: 1049161
name: Knight--Wood House
state: colorado
county: arapahoe
city: Littleton
address: 1860 W. Littleton Blvd.
gers_id: 1d239cbc-4de9-45c2-a09a-d9781fd45969
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.010101075
lat: 39.612961625
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001111
sculpt: sculpt.py
anchor:
  lon: -105.010101075
  lat: 39.612961625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000C9DB5BDBA5405AC028113C1977CE4340BDB7D8A3A6405AC07C0F971C77CE43402E14FAAAA6405AC01EA33CF372CE434082A2C38DA5405AC036E50AEF72CE43408EC3AA8BA5405AC0D64C632074CE4340AC10A0F0A3405AC03050AD1974CE43400514EAE9A3405AC0D5264EEE77CE43409F5CAED9A5405AC010E3DAF577CE4340C9DB5BDBA5405AC028113C1977CE4340
  bbox:
  - -105.0101726
  - 39.6128825
  - -105.0100045
  - 39.6130359
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001111 — Knight--Wood House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 (1925 Bungalow/Craftsman, stucco walls asphalt roof) + Photo 1 viewed: one-story stucco bungalow, broad gable roof dormer, front gable porch wing, grouped windows, raised foundation steps, chimney.

## Match decision

score90 point-in-footprint; adjacent named Knight-Wood House footprint 214m2 at 6m is duplicate outline of same house, rejected in favor of point-in 196m2.
Chosen GERS `1d239cbc-4de9-45c2-a09a-d9781fd45969` v2, score 90.0, dist 0.0 m,
area 196 m², margin 31.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.763972282409668, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-105.010101075, 39.612961625), never the NRHP point [-105.01003273599997, 39.61294967900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.0×14.2 m block (u at 89.4°, front +v), gable_u roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.62 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 6.0 m — Overture 5.76m ~roof peak; eave 3.6 total 6.0 photo form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 04001111 Knight--Wood House (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: front gable porch wing and grouped Craftsman windows barely read; dormer is a rear token and broad gable dominates stucco bungalow
footprintProblem: none
