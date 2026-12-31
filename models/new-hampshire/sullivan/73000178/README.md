---
nrhp_ref: 73000178
name: Sullivan County Courthouse
state: new-hampshire
county: sullivan
city: Newport
address: Court Sq.
gers_id: ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1
overture_version: 3
status: finished
lon: -72.172078813
lat: 43.364536125
eave_height_m: 7.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000178
sculpt: sculpt.py
anchor:
  lon: -72.172078813
  lat: 43.364536125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b71380da030b52c0f193b42ca9ae454069458ab7040b52c04adfb595a8ae45402d44e279040b52c0e6bd20d8a7ae4540da4823b0030b52c0d4388a62a8ae4540d58beb29030b52c00ac84dc3a6ae45409b7c0e87000b52c062218491a8ae45400572e4dc010b52c0ef117bb2acae4540aaaae16c040b52c04ff2d9f0aaae4540b71380da030b52c0f193b42ca9ae4540
  bbox:
  - -72.1721629
  - 43.3644642
  - -72.1719072
  - 43.3646453
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000178 — Sullivan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
1825-26 brick Federal rectangular 2.5-storey, rectangular two-storey wing with bell tower centered on long facade, high gable roof plain boxed cornice with returns, low-gabled bell-tower wing, recessed fan architrave door with sidelights, flat Palladian window. Photo: gabled front wing + open belfry cupola left, long brick block right with regular sash, end chimney.

## Match decision
confident score46.9 dist6.7m name 'The Old Courthouse' 229.5m2; Newport Opera House 697.8m2 at 20.8m rejected by name/size. Chosen GERS `ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1` v3, score 46.9, dist 6.7 m, area 229.5 m2, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.172078813, 43.364536125), never the NRHP point (-72.17214925799993, 43.364657677000025).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 27.9 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 7.0 m / total 15.2 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 3.20): duplicate-GERS investigation — footprint ab7f5d08 'The Old Courthouse' (229.5m2, h6.05) is THIS building: nearest to 73000178 NRHP point/Court Sq., name and 1825 Federal form match. The duplicate claimant 80000383 Town Hall and Courthouse (20 Main St) is the wrong identity here; its likely correct footprint is d43be2d2-0dcd-4461-bc3f-f1daef83f531 'Newport Town Hall' (30x21m bbox, h11.79, civic) north of this building — not edited here (outside assigned refs), flagged for its fix round. Geometry: bell-tower wing centred on long facade, north two-storey wing added, solid pyramid replaced with open belfry (corner columns, arches) and domed/conical cap, Palladian flanking lights added.

## Judge reviews

# Judge review — 73000178 Sullivan County Courthouse
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Resolve the duplicate GERS claim: this footprint is also claimed by 80000383 Town Hall and Courthouse; one of the two identities is wrong.
footprintProblem: unsure-match

Brick Federal block, gabled bell-tower wing, Palladian/arch window over recessed door, boxed cornice band and end chimney match nomination and photo.
North two-storey wing is missing and the tower wing sits toward the end rather than centered on the long facade.
Cupola is a solid pyramid, not the open belfry with domed cap in the photo.
Footprint score/name look strong in isolation, but the identical GERS in 80000383 makes identity unverified.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Front sash partly hidden behind centered wing and Palladian window is simplified; wings extend beyond the 229.5 m2 outline.
footprintProblem: too-small
Duplicate-GERS investigation in README resolves identity to this 'The Old Courthouse' footprint by name/point/form; other claimant flagged, not edited here.
Bell-tower wing centered, north wing added, solid pyramid replaced by open belfry with columns/arches and domed cap matching photo silhouette.
Improvement from prior mean 3.20; no window-regularity regression.
