---
nrhp_ref: '82003699'
name: Oologah Bank
state: oklahoma
county: rogers
city: Oologah
address: 105 S. Maple St.
gers_id: bcf780d0-72d1-4177-876b-2ac049030466
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged/oversize footprint
lon: -95.70998877
lat: 36.44691373
eave_height_m: 4.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003699
sculpt: sculpt.py
anchor:
  lon: -95.70998877
  lat: 36.44691373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031ccae2072ed57c08bb443b23639424007640a3172ed57c0ce6dc2bd32394240fdaab7616fed57c0e07c8f9f32394240eb6dd85b6fed57c0b0c4a81034394240148ec5db6fed57c0c201881634394240503349d16fed57c0ae00f0993639424031ccae2072ed57c08bb443b236394240
  bbox:
  - -95.7100947
  - 36.4468574
  - -95.7099218
  - 36.4469817
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged/oversize footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003699 — Oologah Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged/oversize footprint. No judge scores claimed; awaiting independent judge.

## Evidence

1906 Oologah Bank, 1-story five-sided row commercial 25x40ft brick, flat roof 2ft parapet polychromatic toothing, segmental relieving arches over entrances/windows, large display windows, corner entry. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `bcf780d0-72d1-4177-876b-2ac049030466` v4, score 38.5, dist 1.5 m,
area 181.9 m², sources Microsoft ML Buildings, name None.
score38.5 dist1.5m area182 margin6.2; footprint oversize/merged vs 93m2 bank, identity_held merged.
Anchor = footprint ring vertex-mean (-95.70998877, 36.44691373), never the NRHP point
(-95.71011049199996, 36.446904621000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.56×16.48 m block on footprint axes
   (u at -21.1°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held merged/oversize footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.4 m / total 5.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
