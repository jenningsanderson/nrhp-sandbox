---
nrhp_ref: '82000177'
name: Aiken's Hotel
state: idaho
county: ada
city: Eagle
address: 99 E. State St.
gers_id: 19128e81-7139-4368-b492-6996af528cc0
overture_version: 2
status: finished
held_reason: null
lon: -116.352882
lat: 43.6949525
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000177
sculpt: sculpt.py
anchor:
  lon: -116.352882
  lat: 43.6949525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ae42b8194165dc04fce50dcf1d845408ae42b8194165dc0b1f7e28bf6d84540e3c798bb96165dc0b1f7e28bf6d84540e3c798bb96165dc04fce50dcf1d845408ae42b8194165dc04fce50dcf1d84540
  bbox:
  - -116.35295
  - 43.694881
  - -116.352814
  - 43.695024
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000177 — Aiken's Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"rectangular two-story molded concrete block structure with single-light double-hung sash windows, paneled single-light doors, and a small, one-story concrete block rear ell; classically massed porch posts and a denticulated cornice; front porch enclosure a recent reversible alteration, photo shows restoration in progress (view from northeast)"

## Match decision

Nearest candidate, 11.0x15.9 m rectangle at 99 E. State St., converging with two-story block plus rear ell; Old State Saloon and Bodacious Pig candidates rejected as named neighbouring commercial buildings 29-34 m away with larger footprints.
Chosen GERS 19128e81-7139-4368-b492-6996af528cc0 v2 score 19.7 dist 20.3 m
area 173.0 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.352882, 43.6949525), never the NRHP point
(-116.35320215599995, 43.69501220300003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.0 m / total 7.6 m from documented dimensions
where given and photo proportion. Wall [0.72, 0.7, 0.66, 1], roof [0.32, 0.3, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Rear ell exact plan and porch post count from photo proportion; roof behind parapet not documented.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/4/3/4 = 3.8
Verdict: PASS
Largest discrepancy: ashlar texture blocks are overscaled for molded concrete block
footprintProblem: none
Z-buffered renders show the two-story rectangular block, four upper sash windows, porch posts and doors on the front, side windows, denticulated cornice band, and one-story rear ell, matching the nomination and northeast photo; footprint 11.0x15.9 m converges with the building plus ell.
