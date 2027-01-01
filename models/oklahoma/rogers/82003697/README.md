---
nrhp_ref: '82003697'
name: Eastern University Preparatory School
state: oklahoma
county: rogers
city: Claremore
address: College Hill
gers_id: fdeb58ef-833a-48fb-aec3-e1ed256c9cd6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held named candidate, footprint includes
  additions
lon: -95.63497593
lat: 36.32028918
eave_height_m: 8.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003697
sculpt: sculpt.py
anchor:
  lon: -95.63497593
  lat: 36.32028918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000006ef13a2c9ee857c0632992af04294240ddf934dda1e857c0795ff0c407294240f4f34b69a2e857c0a4b6c31506294240b3d30feaa2e857c03e05c078062942407773a72aa3e857c0452454ba0529424029d65f65a3e857c068cc24ea05294240faade7b5a3e857c07ac784f3042942409b351da6a2e857c039f29b1d0429424082604491a4e857c0b48295f9fd284240f91d79d6a4e857c0dd2f551ffe284240c9f50027a5e857c031be1e02fd284240871ae0dda5e857c0e47cfb84fd284240f9ecca78a5e857c0ad6301b8fe284240e68f0eb4a7e857c065f382990029424009073186a8e857c0e939330bfe284240c360a351a6e857c002261532fc284240cf53782ba6e857c04976b691fc284240226c787aa5e857c08b7fe9fefb284240d5b727a3a5e857c0e5caea67fb2842402fd8b221a4e857c0fd6e151ffa28424011bf0754a4e857c039735996f9284240d04543c6a3e857c01ba26538f9284240415d4997a3e857c02d978dcef92842408324fd07a2e857c04b40a77bf8284240018e9834a1e857c014f36217fb28424054ba055ca1e857c0e59cd843fb284240c014d4a6a0e857c0374d4464fd284240795105ed9fe857c041c17bfdff2842406140e54e9fe857c09aa4e83702294240a9c1340c9fe857c0b8bd9305022942406ef13a2c9ee857c0632992af04294240
  bbox:
  - -95.6352859
  - 36.3200831
  - -95.6346541
  - 36.3205496
publishable: false
footprint_problem: none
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
    iteration continues; awaiting judge; identity_held named candidate, footprint
    includes additions
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003697 — Eastern University Preparatory School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held named candidate, footprint includes additions. No judge scores claimed; awaiting independent judge.

## Evidence

1909 Preparatory Hall 147x62ft red brick painted white 1950s, 2 stories+raised basement, flat roof parapet ~4ft, colossal Ionic portico triangular pediment, dome on rectangular base above portico, paired windows, brick friezes/labels, rear elevator/wing additions. Photos p1 front/p3 rear viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `fdeb58ef-833a-48fb-aec3-e1ed256c9cd6` v2, score 27.8, dist 25.4 m,
area 1156.9 m², sources OpenStreetMap, Microsoft ML Buildings, name Preparatory Hall.
Named 'Preparatory Hall' candidate rejected-nearest logic: score27.8 dist25.4m area1157 (additions) vs Baird Hall 3034m2; name+size convergence, identity_held.
Anchor = footprint ring vertex-mean (-95.63497593, 36.32028918), never the NRHP point
(-95.63543533499995, 36.32005797100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.58×40.28 m block on footprint axes
   (u at 55.4°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held named candidate, footprint includes additions") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 8.8 m / total 11.2 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
