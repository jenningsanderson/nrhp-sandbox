---
nrhp_ref: 92000808
name: Curtis School
state: colorado
county: arapahoe
city: Greenwood Village
address: 2349 E. Orchard Rd.
gers_id: 57fef4dd-7ed1-472e-867c-f76c5254a2a4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 1.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.9607383
lat: 39.61058256666667
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000808.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000808.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000808
sculpt: sculpt.py
anchor:
  lon: -104.9607383
  lat: 39.61058256666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001F0000000C0742B2803D5AC08BA548BE12CE4340E0A0BDFA783D5AC0FC1873D712CE43406956B60F793D5AC0EA961DE21FCE4340B6BFB33D7A3D5AC0191BBAD91FCE43409E7DE5417A3D5AC0A73FFB9122CE43409337C0CC773D5AC077BB5E9A22CE43407BF5F1D0773D5AC0A46FD23428CE43402B6EDC627E3D5AC003780B2428CE4340132C0E677E3D5AC09E7E501729CE43400EBDC5C37B3D5AC06EFAB31F29CE43400EBDC5C37B3D5AC014AFB2B629CE43406EDFA3FE7A3D5AC014AFB2B629CE43403E5B07077B3D5AC07C61325530CE43402881CD39783D5AC04CDD955D30CE43402881CD39783D5AC0D4449F8F32CE4340E6779ACC783D5AC0D4449F8F32CE4340CE35CCD0783D5AC09221C7D633CE4340CC99ED0A7D3D5AC0C2A563CE33CE4340E4DBBB067D3D5AC0529ACDE330CE434084D382177D3D5AC0529ACDE330CE43409C1551137D3D5AC06C921FF12BCE434084B9DDCB7D3D5AC06C921FF12BCE434025B1A4DC7D3D5AC07E1AF7E637CE434094A2957B813D5AC0DD2230D637CE434053B3075A813D5AC03868AF3E1ECE434094A2957B813D5AC03868AF3E1ECE434094A2957B813D5AC0D993C0E61CCE43407C462234823D5AC0D993C0E61CCE43409488F02F823D5AC0522CB7B41ACE4340C440D7BE803D5AC022A81ABD1ACE43400C0742B2803D5AC08BA548BE12CE4340
  bbox:
  - -104.961072
  - 39.609947
  - -104.960437
  - 39.611081
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 1.5
  scores_massing_openings_features_materials_footprint:
  - 1.0
  - 1.5
  - 1.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 1.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000808 — Curtis School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1914 one-story red brick school hipped wood-shingle roof wide eaves, projecting gabled entrance bay stone trim, central bell tower, L plan, moved 1987.

## Match decision

score90 point-in but 4750m2 merged modern campus flagged.
Chosen GERS `57fef4dd-7ed1-472e-867c-f76c5254a2a4` v2, score 90.0, dist 0.0 m,
area 4750 m², margin 90.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.743443965911865, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.9607383, 39.61058256666667), never the NRHP point [-104.96093065199994, 39.61013214800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 125.2×54.7 m block (u at -89.5°, front +v), hip roof, 1 story.
2. Openings/features: 5 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.2 m / total 7.2 m — Overture 4.74m ~eave; hip total 7.2 tower above.
Gaps/inference: extents campus-scale. Mapillary not used.

## Judge reviews

# Independent judge — 92000808 Curtis School (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1/1.5/1/3/1 = 1.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: one-story brick school with projecting gabled entrance and central bell tower modelled as vast flat campus slab; identity features absent
footprintProblem: oversize-merged — 4750m2 modern campus footprint
