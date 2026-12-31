---
nrhp_ref: "87001421"
name: Painted Desert Inn
state: arizona
county: apache
city: Petrified Forest National Park
address: Off US 40
gers_id: 58e6c79d-ed3f-4d21-a3bf-ac99801031e8
overture_version: 2
status: held
held_reason: "awaiting judge; duplicate GERS with 75000217 (same building)"
lon: -109.78878669
lat: 35.08385148
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001421
sculpt: sculpt.py
anchor:
  lon: -109.78878669
  lat: 35.08385148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e48233f87b725bc080d01f3fc08a4140254113bc7c725bc0141a2dacc08a414084fb5cc87e725bc0f60b76c3b68a41400eba298a7c725bc0322a5f86b58a41409d18ed4c7c725bc0d896a6adb68a4140a9af9dde7b725bc09c8c2ac3b88a41401a0f5b1f7b725bc0c581a158b88a4140dff6a9cf7a725bc00c42d4d8b98a41406e861bf079725bc00080ad5cb98a41404b992f8a79725bc047ca1649bb8a41404be1e6f978725bc0932ddc03be8a41408bb0975c7b725bc0e0c4eb55bf8a4140fd998b097b725bc032bd0ee6c08a4140851ed6c07b725bc08b4a8f4bc18a4140e48233f87b725bc080d01f3fc08a4140
  bbox:
  - -109.7889882
  - 35.0836647
  - -109.7886338
  - 35.0840239
---

# 87001421 — Painted Desert Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

Painted Desert Inn (NHL): Pueblo Revival plastered stone/adobe, walls 2+ ft thick, multiple flat parapeted roofs at varied heights, projecting peeled-log vigas and canales, paired wood casements, covered porch/deck levels, rectangular clerestory penthouse over skylight, short chimneys, rounded wall edges, buttresses. Photo viewed: stepped parapeted masses, viga rows, porch. Duplicate listing 75000217 is same building/footprint, not separately sculpted.

## Match decision

Chosen GERS `58e6c79d-ed3f-4d21-a3bf-ac99801031e8` v2, score 25.0, dist 180.1 m,
area 653.1 m², sources OpenStreetMap, Microsoft ML Buildings. exact-name candidate, score 25.0 (name-sim 1.00), dist 180.1 m from NHL point, area 653.1 m2; same GERS is top candidate for 75000217 (score 55.0, polygon-overlap) confirming identity. Identity high; duplicate-GERS with 75000217 flagged, model placed under NHL ref only.
Anchor = footprint ring vertex-mean (-109.78878669, 35.08385148), never the NRHP point
(-109.78951894399995, 35.08554307600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.3×13.1 m block on footprint axes (u at 71.2°,
   centre offset -3.8,5.5 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.00): rectangular-plus-wings plan replaced with irregular multi-level stepped masses following the footprint outline (south edge steps eastward, NE protrusion, varied parapet heights); paired wood casements, viga rows + canales on stepped south faces, flagstone terrace with low wall in centre notch, buttresses on east south wall, covered porch over terrace, pink earth-toned stucco. Awaiting re-judge.

Heights eave 4.6 m / total 6.8 m from nomination form, documented
dimensions and photo proportion. Wall [0.8, 0.66, 0.54, 1], roof [0.62, 0.52, 0.44, 1], accent [0.38, 0.26, 0.18, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.
