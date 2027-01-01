---
nrhp_ref: '77001094'
name: Arcadia Round Barn
state: oklahoma
county: oklahoma
city: Arcadia
address: U.S. 66
gers_id: 72e90ef5-17d4-4306-84c7-19a8a648ec40
overture_version: 1
status: held
held_reason: 'identity_held: score 49.4 name-sim 1.00 ''Arcadia Round Barn'' 15.6m.
  Awaiting judge.'
lon: -97.32598058
lat: 35.66235483
eave_height_m: 6.8
total_height_m: 13.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001094
sculpt: sculpt.py
anchor:
  lon: -97.32598058
  lat: 35.66235483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000005e4c8e96de5458c040aec387c8d44140dcc9969bde5458c01d2098a3c7d4414053fd9474de5458c05fcda6c8c6d44140aca4ba25de5458c0242bbf0cc6d44140470d5cd4dd5458c08fe1b19fc5d441400c0cb496dd5458c05afc016ac5d44140dccfce0edd5458c03c592030c5d441408f352383dc5458c01e12633ec5d441402a87bb1fdc5458c03cb54478c5d441404ea555e3db5458c0ee17fdb2c5d44140e9f6ed7fdb5458c065485f52c6d44140efb6c13fdb5458c01763601dc7d441403161342bdb5458c05e0f26c5c7d4414054dbf236db5458c0eddd7aa8c8d44140b328475cdb5458c0f8cdb348c9d44140fb4ad697db5458c0a587a1d5c9d44140dd312bcadb5458c0e09f5225cad4414095f5f642dc5458c01be61599cad4414059f1b2cbdc5458c0d44dbdc9cad4414030ce2912dd5458c0150f39c7cad44140e87aec78dd5458c0ec6179a1cad44140941dd1f3dd5458c057186c34cad44140a083d327de5458c0da3e3fe7c9d44140a6e4e665de5458c0ecc3d55cc9d441405e4c8e96de5458c040aec387c8d44140
  bbox:
  - -97.3260869
  - 35.6622677
  - -97.325877
  - 35.6624386
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: score 49.4 name-sim 1.00 ''Arcadia Round Barn'' 15.6m.
    Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001094 — Arcadia Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1898 Arcadia Round Barn, 60ft diameter 43ft high, red Permian rock foundation, burr-oak timbering, wood siding/shingles (later green asphalt), small square windows. Photo viewed: round two-story barn, domed/conical roof, loft door.

Cache: `cache-ok7-5/77001094-Text.pdf` + `77001094-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 72e90ef5-17d4-4306-84c7-19a8a648ec40 v1, score 49.4, dist 15.6m, area 280m2, sources ['OpenStreetMap'], evidence ['dist 15.6m', "name-sim 1.00 'Arcadia Round Barn'"], margin 40.8 over next candidate. identity_held: score 49.4 name-sim 1.00 'Arcadia Round Barn' 15.6m. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.32598058, 35.66235483), never the NRHP point
(-97.32576170399994, 35.66221523000007). Model frame u at -14.6°, model 19.0×18.8 m
centred (-0.1, -0.2) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 6.8 m / total 13.1 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.48, 0.36, 1], roof
[0.3, 0.32, 0.3, 1], accent [0.45, 0.34, 0.26, 1], texture clapboard.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 77001094 Arcadia Round Barn
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: round form, conical roof and small square windows read clearly; exact-name footprint area matches 60ft diameter, identity flag overly cautious
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1898 Arcadia Round Barn, 60ft diameter 43ft high, red Permian rock foundation, burr-oak timbering, wood siding/shingles (later green asphalt), small square windows. Photo viewed: round two-story barn, domed/conical roof, loft door. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 72e90ef5-17d4-4306-84c7-19a8a648ec40 v1, score 49.4, dist 15.6m, area 280m2, sources ['OpenStreetMap'], evidence ['dist 15.6m', "name-sim 1.00 'Arcadia Round Barn'"], margin 40.8 over next candidate. identity_held: score 49.4 name-sim 1.00 'Arcadia Round Barn' 15.6m. Awaiting judge. Anch Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
