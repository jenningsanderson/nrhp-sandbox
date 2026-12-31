---
nrhp_ref: '72000195'
name: Tombstone City Hall
state: arizona
county: cochise
city: Tombstone
address: 315 E. Fremont St.
gers_id: d3cde401-75ca-4408-a6a7-b09e37199512
overture_version: 2
status: finished
held_reason: null
lon: -110.06721586
lat: 31.7136152
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000195
sculpt: sculpt.py
anchor:
  lon: -110.06721586
  lat: 31.7136152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039b46dbd4b845bc03dd2e0b6b6b63f40d372fb404d845bc03651f0b9b8b63f402b6d718d4f845bc04dd7b8a3a4b63f40c64e78094e845bc07dd756a2a2b63f4039b46dbd4b845bc03dd2e0b6b6b63f40
  bbox:
  - -110.0673555
  - 31.7134191
  - -110.0671228
  - 31.7137562
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000195 — Tombstone City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Two-story fired red brick city hall, long rectangular mass with narrow 3-bay Fremont facade, arched ground openings, segmented window surrounds with brackets, entablature/frieze bands, ornamental Victorian-Renaissance roof pediment with finials and tall flagpole, small central balcony. Photo 1 viewed; Overture height 10.58m.

## Match decision

Chosen GERS `d3cde401-75ca-4408-a6a7-b09e37199512` v2, score 112.6, dist 0.0 m,
area 341.6 m², name 'Old Tombstone City Hall', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named 'Old Tombstone City Hall', score 112.6 point-in-footprint, area 341.6m2.
Anchor = footprint ring vertex-mean (-110.06721586, 31.71361520), never the NRHP point
(-110.06724680399998, 31.713480743000048).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 9.4×36.4 m on footprint axes
   (u at 158.6°, offset (0.9,3.6) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

Heights eave 8.2 m / total 10.6 m from nomination form and photo proportion.
Wall [0.58, 0.34, 0.28, 1], roof [0.4, 0.38, 0.36, 1], accent [0.9, 0.87, 0.8, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 72000195 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: ornamental pediment is stepped/blocky and balcony is minimal compared with photo, though both are present
footprintProblem: none

## Critique
Long 2-storey red-brick mass, narrow 3-bay Fremont facade with arched openings, regular side windows, entablature bands, pediment/finials, flagpole and central balcony all match nomination/photo. Named point-in-footprint match is exact; height aligns with Overture 10.58m.

## Regression/detail check
Regular arched window rhythm maintained, flagpole/finials are documented silhouette details, no signage invented; balcony/pediment simplification is minor.
