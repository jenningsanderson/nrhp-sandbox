---
nrhp_ref: '80003280'
name: Engels' Dry Goods Store
state: oklahoma
county: oklahoma
city: Luther
address: 114 S. Main St.
gers_id: b53689d1-2bf8-4f9b-9ac2-e47454f31094
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in-footprint but footprint merged block
  2232m2; modelled 25x100ft store at NRHP point. Awaiting judge.'
lon: -97.19554106
lat: 35.66185072
eave_height_m: 5.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003280
sculpt: sculpt.py
anchor:
  lon: -97.19554106
  lat: 35.66185072
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000261c7a8b874c58c0e7a7380ebcd4414061342bdb874c58c002b7eee6a9d4414098f738d3844c58c0f14bfdbca9d441400f4240be844c58c083f92b64aed441406adb300a824c58c0420a9e42aed4414011aad4ec814c58c0d940bad8b4d441400bed9c66814c58c009c556d0b4d441403b71395e814c58c0e486df4db7d44140e7c8ca2f834c58c0847ea65eb7d441402e8f3523834c58c09b728577b9d44140be4f55a1814c58c0fa7abe66b9d44140edd3f198814c58c023da8ea9bbd4414012f8c3cf7f4c58c0b2666490bbd441408942cbba7f4c58c0213eb0e3bfd44140df6fb4e3864c58c044149337c0d44140afeb17ec864c58c03f8ba548bed44140c170ae61864c58c03f8ba548bed4414092ec116a864c58c047b071fdbbd44140261c7a8b874c58c0e7a7380ebcd44140
  bbox:
  - -97.195792
  - 35.66143
  - -97.195296
  - 35.662116
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: point-in-footprint but footprint merged
    block 2232m2; modelled 25x100ft store at NRHP point. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003280 — Engels' Dry Goods Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Engels' Dry Goods Store, Luther: one-story red brick territorial storefront 25x100ft, entresol/mezzanine windows, original wood sashes, hanging canopy, 13ft tin ceiling interior. 114 S Main.

Cache: `cache-ok7-5/80003280-Text.pdf` + `80003280-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS b53689d1-2bf8-4f9b-9ac2-e47454f31094 v2, score 90.0, dist 0.0m, area 2232m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 63.5 over next candidate. identity_held: point-in-footprint but footprint merged block 2232m2; modelled 25x100ft store at NRHP point. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.19554106, 35.66185072), never the NRHP point
(-97.19558779599998, 35.66164375500006). Model frame u at 88.4°, model 7.6×30.5 m
centred (-23.0, 3.6) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 5.4 m / total 6.1 m from nomination
stories/dimensions and photo proportion. Wall [0.58, 0.34, 0.28, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.8, 0.74, 0.64, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in-footprint but footprint merged block 2232m2; modelled 25x100ft store at NRHP point.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003280 Engels' Dry Goods Store
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged block 2232m2; modelled 25x100ft store at NRHP point.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Engels' Dry Goods Store, Luther: one-story red brick territorial storefront 25x100ft, entresol/mezzanine windows, original wood sashes, hanging canopy, 13ft tin ceiling interior. 114 S Main. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS b53689d1-2bf8-4f9b-9ac2-e47454f31094 v2, score 90.0, dist 0.0m, area 2232m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 63.5 over next candidate. identity_held: point-in-footprint but footprint merged block 2232m2; modelled 2 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged block 2232m2; modelled 25x100ft store at NRHP point.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Engels' Dry Goods Store, Luther: one-story red brick territorial storefront 25x100ft, entresol/mezzanine windows, original wood sashes, hanging canopy, 13ft tin ceiling interior. 114 S Main. Cache: `cache-ok7-5/80003280-Text.pdf` + `80003280-Photos.pdf` (sequential fetch, no 429). Mapillary not used. Engels' Dry Goods Stage-5 fix components: storefront, canopy, reveals (evidence-supported: storefront, canopy, reveals; unsupported/generic: none); triangles 748->858, bbox [33.0, 5.5, 8.9]->[34.8, 5.5, 8.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
