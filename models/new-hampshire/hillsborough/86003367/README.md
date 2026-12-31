---
nrhp_ref: 86003367
name: Harrington--Smith Block
state: new-hampshire
county: hillsborough
city: Manchester
address: 18--52 Hanover St.
gers_id: e1cb0b71-6932-4a07-bb54-d96267a46ff0
overture_version: 1
status: finished
held_reason: null
lon: -71.46206838285714
lat: 42.99116010857143
eave_height_m: 15.5
total_height_m: 17.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003367
sculpt: sculpt.py
anchor:
  lon: -71.46206838285714
  lat: 42.99116010857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000024000000ca51802898dd51c09a95ed43de7e454076f464a398dd51c09a95ed43de7e454017d522a298dd51c0a9b17389d97e4540ee44a40197dd51c03d714a8ad97e4540446cb07092dd51c067f0f78bd97e45403b2f5fa88ddd51c04fae2990d97e4540538e6e298cdd51c0e46d0091d97e454012cdf22b8cdd51c075c707e2e17e454071ec342d8cdd51c08a2540a8e67e4540bd699f338edd51c060a692a6e67e45405e4a5d328edd51c086bc2f78e27e454093fe5e0a8fdd51c086bc2f78e27e4540c99ef3098fdd51c0f2785a7ee07e4540fe3e88098fdd51c0466348a9df7e45409ea6e03a90dd51c0b1a371a8df7e4540d446753a90dd51c0fa13f0c6dd7e4540099f52ca90dd51c0fa13f0c6dd7e4540d4febdca90dd51c076a565a4de7e45407421fbc591dd51c0e1e58ea3de7e4540aac18fc591dd51c0be9f1a2fdd7e4540dfbd480d92dd51c03660ebaddc7e4540cd0aa07392dd51c03660ebaddc7e4540c7a6f0fb92dd51c0a1a014addc7e454091065cfc92dd51c041086ddedd7e4540a3b6685c93dd51c041086ddedd7e45401a468b7d93dd51c0c4e68821de7e454079ef03eb93dd51c059a65f22de7e45409c80cb0894dd51c0ac4896dddd7e4540fb29447694dd51c0ac4896dddd7e4540fb29447694dd51c023efc110de7e45404277499c95dd51c08e2feb0fde7e45404277499c95dd51c0c4149b45de7e4540ca541c6297dd51c02f55c444de7e4540249d819197dd51c035b6d782de7e45403b6986f997dd51c035b6d782de7e4540ca51802898dd51c09a95ed43de7e4540
  bbox:
  - -71.4624413
  - 42.9910137
  - -71.4616798
  - 42.9914141
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 86003367 — Harrington--Smith Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1881 Harrington-Smith Block, Queen Anne red pressed brick, 200ft Hanover St facade, originally 4-story main block 50ft deep with ells 98ft to Derryfield Lane and central Opera House; west ell + opera house fire-demolished 1985, certified rehab; symmetrical south facade, 8 storefront bays, brick piers full height with copper caps, central entrance pavilion + 2 subordinate pavilions corbelled to gabled pediments with finials, cast-iron storefront cornice, corbelled brackets + sandstone string course between 3rd/4th, reticulated red/buff frieze, pressed-metal cornice, 3 upper stories of patterned fenestration. Photo 1 west+south viewed.

## Match decision

Chosen e1cb0b71 1304.5m2 score90 dist0 point-in-footprint, 61.9m facade = 200ft, east ell surviving to north, demolished west ell/opera notch in outline; adjacent 14bebb19 is Old Post Office Block (86003364), rejected here. Confident. Identity: confident. Score 90.0, dist 0.0 m,
area 1304.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.46206838285714, 42.99116010857143), never the NRHP point
(-71.46184601599998, 42.99115044600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.

Heights eave 15.5 m / total 17.3 m. Eave 15.5m/total 17.3m central pediment (finial 18.1m), 4 stories from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86003367 Harrington--Smith Block
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Add finials to the two subordinate pavilions and the reticulated red/buff frieze; pavilions currently barely project.
footprintProblem: none

200 ft Hanover facade, four stories, eight storefront bays, full-height piers with copper caps and three pavilions with gabled pediments match Section 7/photo; adjacent Old Post Office correctly rejected.
Upper fenestration is a regular 24-window rhythm over three stories with string courses and bracketed cornice.
Surviving east ell modelled and demolished west ell/opera notch respected, though rear rehab blocks are plain invented slabs.
Patterned Queen Anne fenestration/frieze and subordinate finials are simplified; central finial present.
