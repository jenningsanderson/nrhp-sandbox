---
nrhp_ref: 00001309
name: Beckley Feed and Hardware Company
state: west-virginia
county: raleigh
city: Beckley
address: 405 Prince St.
gers_id: 8d119a06-c524-4707-a250-43ddde30acd7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.1940704
lat: 37.77366266666667
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001309
anchor:
  lon: -81.1940704
  lat: 37.77366266666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008e1887446b4c54c08613e2db05e342409a2265306b4c54c07f5072e206e342406a5c493c6a4c54c086274fb406e34240f9d115116a4c54c0494be5ed08e342406362f3716d4c54c03df94f9209e34240c8e248b16d4c54c08098295206e342408e1887446b4c54c08613e2db05e34240
  bbox:
  - -81.1941951
  - 37.7736163
  - -81.1939738
  - 37.7737296
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001309 — Beckley Feed and Hardware Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

1935 glazed ceramic block 2-story older section flat profile street, angled sides, loading docks two sides, shed awning over door, multi-light wood windows, built-up tar roof; 1951 one-story brick wing wall of horizontal-light windows, centre double door, roof parapet signage (lettering not modelled); basement 133 ft long width 30-57 ft, sales+warehouse 7700 sq ft. Photo 1 viewed: long low storefront block.

## Match decision

FLAGGED PARTIAL/FRAGMENTED: top score 34.2 dist 5.8 m only 183.9 m2 vs documented ~715 m2 main floor/40 m basement; 2nd candidate 321.1 m2 also fragment. Footprint is a fragment of the complex (split/demolished?). Modelled documented two-section form compressed into top footprint; do not treat as full extent. Judge verify identity/extent.
Anchor = footprint ring vertex-mean (-81.1940704, 37.77366266666667),
never the NRHP point [-81.19393192099994, 37.77363743500007]. Footprint 183.9 m2,
dist 5.8 m, score 34.2, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 7.6 m. Eave 7.0/total 7.6 (parapet) from 2-story section+photo; Overture height 4.71 not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 2.40, re-judge pending, status held): partial/fragment footprint explicitly labelled — modelled documented sub-volume only (1935 glazed-ceramic section + 1951 brick wing front within fragment), not the full ~715 m2 extent; second fragment not in embedded footprint, full extent unverified, footprint fit may honestly stay <3. Glazed ceramic vs 1951 brick distinguished, horizontal-light wing + centre double door as front read (front-view render), regular multi-light windows, angled sides both flanks, loading docks with dock doors, blank signage parapet field (lettering unmodelled), inset tar roofs.
