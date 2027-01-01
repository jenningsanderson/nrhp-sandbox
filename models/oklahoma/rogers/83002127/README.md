---
nrhp_ref: '83002127'
name: Mendenhall's Bath House
state: oklahoma
county: rogers
city: Claremore
address: 601 E. 7th St.
gers_id: 23f9a9e6-b67d-4002-85b2-55885b55b96e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.60072756
lat: 36.31090699
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002127
sculpt: sculpt.py
anchor:
  lon: -95.60072756
  lat: 36.31090699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a1dd7c7e73e657c036de67a6c52742400148122972e657c0ad9e3825c5274240f02774a870e657c08a75aa7ccf2742400dc8b9a871e657c0668522ddcf274240cc6262f371e657c0d8463cd9cd274240ddcab7e372e657c0a219d533ce27424007a6892d73e657c050977b37cc2742404293c49272e657c09e34c3fccb274240a1dd7c7e73e657c036de67a6c5274240
  bbox:
  - -95.6007992
  - 36.3107039
  - -95.6006261
  - 36.311031
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002127 — Mendenhall's Bath House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; merged/long footprint. No judge scores claimed; awaiting independent judge.

## Evidence

1903 Mendenhall Bath House 56x40ft 2-story red brick, flat roof 3ft parapet, two-tier front porch slanting roof decorative wrought-iron posts on concrete pedestals, wooden lintels, rear tanks/well house not modelled. Photos p1 porch/p3 side+1-story neighbour viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `23f9a9e6-b67d-4002-85b2-55885b55b96e` v4, score 90.0, dist 0.0 m,
area 279.0 m², sources Microsoft ML Buildings, name None.
score90 point-in area279; footprint 36x11.3m long/merged vs 17x12.2m bath house, merged flagged.
Anchor = footprint ring vertex-mean (-95.60072756, 36.31090699), never the NRHP point
(-95.60071728299994, 36.310904821000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.26×11.1 m block on footprint axes
   (u at 78.5°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("footprint merged: merged/long footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.8 m / total 7.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
