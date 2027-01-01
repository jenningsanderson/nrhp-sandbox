---
nrhp_ref: '84001950'
name: Camden County Jail
state: north-carolina
county: camden
city: Camden
address: NC 343
gers_id: 9f86f43a-e146-4e57-8e0e-8a59a85e42f9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m score 31.8<34, dims corroborate
lon: -76.17458875
lat: 36.3290719
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001950
sculpt: sculpt.py
anchor:
  lon: -76.17458875
  lat: 36.3290719
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000055af11772b0b53c0380c8bf61d2a424055675a072c0b53c0c02bddb8202a4240543310702d0b53c01f7ccd17202a4240e335afea2c0b53c0985c7b551d2a424055af11772b0b53c0380c8bf61d2a4240
  bbox:
  - -76.1746483
  - 36.3290202
  - -76.1745279
  - 36.3291236
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m score 31.8<34, dims corroborate
  sculptor_agent: aa2f9093-c217-4ccc-a148-09c0e44236ff nc5
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001950 — Camden County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910 former Camden County Jail: two-story nearly-square brick building approx 29x24 ft, high slate hip roof, segmentally arched 4/4 windows, corbelled brick cornice, concrete foundation, interior end chimney on each side elevation with corbelled cap, front three bays, sides two bays, rear four bays first story / single central bay second, single entrance.

Evidence quality: NPS Text/Photos PDFs in cache-shared are the 22,151-byte
"not yet digitized" placeholder for this ref (checked 2026-12-31 tranche);
description above is from the NC HPO nomination text extract / nomination
summary retrieved by web search, not from NPS photos. No photos viewed;
colours are conventional for the documented materials and flagged as inference
where not documented. Mapillary not used.

## Match decision

Chosen candidate 0: score 31.8, dist 8.2 m, area 79.9 m2, footprint 10.2x8.1 m vs nomination 8.8x7.3 m (29x24 ft) - size convergence; nearest <=25 m assumptive rule, identity_held flagged. Rejected candidate 1 (376 m2, 12.5 m, far too large) and named Sheriff/Courthouse complex footprints north. Wiki list coords 36.329167,-76.174583 sit ~11 m from footprint centroid.
Chosen GERS `9f86f43a-e146-4e57-8e0e-8a59a85e42f9` v1, score 31.8, dist 8.2 m,
area 79.9 m², sources ['OpenStreetMap'], Overture ML height None.
Anchor = footprint ring vertex-mean (-76.17458875, 36.32907190), never the NRHP point
(-76.17472990299996, 36.32906838500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -71.7°),
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; inferred
   rhythm on undocumented elevations follows the documented pattern.
3. Refinement: cornice/foundation bands, chimneys, porch/portico, steps as
   documented; lettering not modelled.

Heights eave 7.0 m / total 10.0 m from storey count and
nomination/photo proportion (see sculpt.py SPEC note). Gaps/inference are
flagged in held_reason and the match decision above.

## Judge reviews

Awaiting independent judge (separate agent; no JUDGE.md written by sculptor).
