---
nrhp_ref: '79001695'
name: Columbus County Courthouse
state: north-carolina
county: columbus
city: Whiteville
address: Bounded by Madison and Jefferson Sts. circle
gers_id: af4de39f-6043-416b-a177-3d6797a8b3ab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues; NRHP point in neighbouring building; exact-name footprint 98.5m
  away chosen
lon: -78.70359719
lat: 34.33871206
eave_height_m: 9.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001695.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001695.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001695
sculpt: sculpt.py
anchor:
  lon: -78.70359719
  lat: 34.33871206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000c63b1b4d09ad53c0520e6613602b4140adaef9a70aad53c03423cd69602b41405af5b9da0aad53c0ffb91e3b5e2b4140c5d622580bad53c0826a285a5e2b4140bfe83c740bad53c08f0475255d2b41400c10bba50bad53c066d3b6065b2b414089ec832c0bad53c078e283e85a2b41405fb2f1600bad53c0a3810ea9582b4140a2bec0070aad53c0c16ca752582b4140a7f1c1210aad53c0fdb8a239572b414084a8b17309ad53c0c2ce030e572b4140fb20cb8209ad53c0a4a1eb67562b4140850a0e2f08ad53c0ec0b3213562b4140742f8be406ad53c0f2b4fcc0552b41409d972fd406ad53c0865a2e76562b41408c74f51906ad53c08c310b48562b41405cc246fe05ad53c05618117b572b4140e0a69ab404ad53c0f180b229572b4140e0617f7e04ad53c0e456f77e592b41407b8505f703ad53c0a367695d592b4140fed9eacd03ad53c042870a1f5b2b41406f08fab003ad53c030e8ce5d5c2b41409f2dd62604ad53c089192b7b5c2b4140c86768f203ad53c05e7aa0ba5e2b4140fdbca94805ad53c017105a0f5f2b414039622d3e05ad53c0e715f4835f2b4140af30332207ad53c00a1ae9fb5f2b4140cc400a4309ad53c0a596f782602b4140c63b1b4d09ad53c0520e6613602b4140
  bbox:
  - -78.7038359
  - 34.3385545
  - -78.7033503
  - 34.3388828
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues; NRHP point in neighbouring building; exact-name footprint
    98.5m away chosen
  sculptor_agent: aa2f9093-c217-4ccc-a148-09c0e44236ff nc5
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001695 — Columbus County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1914-15 Columbus County Courthouse, Joseph F. Leitner: two-story Neo-Classical Revival brick with concrete details, basically rectangular, entrance pavilions project from all four elevations, pedimented tetrastyle Doric portico over main entrance recessed in two-story segmental arch below second-story balcony with turned balustrade, flanking bays in broad two-story segmental arches with three-part windows separated by flat panel spandrels, Doric cornice wraps building, building name on architrave above each entrance, brick corner pilasters with concrete capitals on concrete water table. Proposed dome was eliminated for cost - no dome modelled.

Evidence quality: NPS Text/Photos PDFs in cache-shared are the 22,151-byte
"not yet digitized" placeholder for this ref (checked 2026-12-31 tranche);
description above is from the NC HPO nomination text extract / nomination
summary retrieved by web search, not from NPS photos. No photos viewed;
colours are conventional for the documented materials and flagged as inference
where not documented. Mapillary not used.

## Match decision

REJECTED candidate 0 (score 90.0 point-in-footprint, 1475.4 m2, unnamed) as the neighbouring annex/office building west of the circle. Chosen candidate 1: exact name 'Columbus County Courthouse' (name-sim 1.00), score 25.0, dist 98.5 m from NRHP point, area 1216.6 m2, ML height 9.38 m; its centroid (-78.70360,34.33872) matches the published courthouse location 100 Courthouse Circle (34.338768,-78.703614) within ~6 m. Identity confidence high by name+address convergence; NRHP point is offset into the wrong building, flagged identity_held.
Chosen GERS `af4de39f-6043-416b-a177-3d6797a8b3ab` v2, score 25.0, dist 98.5 m,
area 1216.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], Overture ML height 9.38099193572998.
Anchor = footprint ring vertex-mean (-78.70359719, 34.33871206), never the NRHP point
(-78.70446964899998, 34.33793810800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -8.5°),
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; inferred
   rhythm on undocumented elevations follows the documented pattern.
3. Refinement: cornice/foundation bands, chimneys, porch/portico, steps as
   documented; lettering not modelled.

Heights eave 9.4 m / total 11.0 m from storey count and
nomination/photo proportion (see sculpt.py SPEC note). Gaps/inference are
flagged in held_reason and the match decision above.

## Judge reviews

Awaiting independent judge (separate agent; no JUDGE.md written by sculptor).
