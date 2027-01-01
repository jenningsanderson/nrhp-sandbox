---
nrhp_ref: "83004655"
name: "Merchants Transfer and Storage"
state: oklahoma
county: oklahoma
city: "Oklahoma City"
address: "l9 E. California"
gers_id: c9b7d20d-08f4-4f0f-b066-94909ca76332
overture_version: 1
status: held
held_reason: "awaiting independent judge; unjudged stage-3 candidate; Duplicate GERS with Oklahoma Hardware: merged footprint; modelled western half only, flagged merged/shared."
lon: -97.51102516
lat: 35.46563708
eave_height_m: 12
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004655
sculpt: sculpt.py
anchor:
  lon: -97.51102516
  lat: 35.46563708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004938e3eab66058c0e9a4ad0095bb4140b75f3e59b16058c0967840d994bb4140e1b0d936b16058c06c2ae67ba1bb414073897ec8b66058c054162aa4a1bb41404938e3eab66058c0e9a4ad0095bb4140
  bbox: [-97.5111644, 35.46548, -97.5108163, 35.4658704]
---

# 83004655 — Merchants Transfer and Storage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story Merchants Transfer/Commercial Warehouse 1909; photo: red-brick warehouse east of two-story Avery, five front bays, large sash windows, central raised entry with steps, corbelled parapet/sign band, flat roof.

## Match decision

Chosen GERS `c9b7d20d-08f4-4f0f-b066-94909ca76332` v1, score 90.0, dist 0.0 m,
area 1314.1 m², candidate name 'University of Central Oklahoma', sources ['OpenStreetMap'].
Duplicate GERS with Oklahoma Hardware: merged footprint; modelled western half only, flagged merged/shared.
Anchor = footprint ring vertex-mean (-97.51102516, 35.46563708), never the NRHP point
(-97.51096078099994, 35.46567280900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×43.2 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 8 side bays, 3 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,sign,steps); sign lettering not modelled.

Heights eave 12 m / total 12.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.
