---
nrhp_ref: '85001752'
name: Murdock, Sabin S., House
state: minnesota
county: swift
city: Murdock
address: Clara Ave.
gers_id: a48dac62-cc8e-4a87-92af-7933d9265320
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 33.5/6.5m'
lon: -95.39001905
lat: 45.2244625
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001752
sculpt: sculpt.py
anchor:
  lon: -95.39001905
  lat: 45.2244625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b8eb00e3f4d857c0d56a5908bc9c464053094fe8f5d857c07ca98e0bbd9c4640db5ceb41f7d857c0d6427f57ba9c4640413f9d3cf6d857c030044a54b99c4640b8eb00e3f4d857c0d56a5908bc9c4640
  bbox:
  - -95.3900914
  - 45.2244058
  - -95.3899467
  - 45.2245192
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 33.5/6.5m'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001752 — Murdock, Sabin S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1878 Victorian house, clapboard, fieldstone foundation, hipped roof with overhanging bracketed eaves, hipped-roof front porch on slender square columns (later partly enclosed, photo shows enclosed porch across front), paired narrow 1/1 windows in pedimented dog-eared frames evenly spaced on main facade, 2/2 side/rear, central entrance with transom, corner pilasters, one-story rear wing hipped. Photos viewed.

## Match decision

Chosen GERS `a48dac62-cc8e-4a87-92af-7933d9265320` v1, score 33.5, dist 6.5 m,
area 67.1 m², sources OpenStreetMap, evidence ['dist 6.5m'].
awaiting judge; identity_held: score 33.5/dist 6.5m assumptive nearest, footprint depth truncated vs porch+rear wing. Anchor = footprint ring vertex-mean (-95.39001905, 45.22446250), never the NRHP point [-95.39008532899999, 45.224361689000034].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -5.6..5.6, v -3..3 m at 54.7°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.55, 0.52, 0.46, 1], roof [0.3, 0.28, 0.27, 1], accent [0.88, 0.85, 0.78, 1], texture clapboard.
Heights eave 6.2 m / total 8.4 m. Eave 6.2m/total 8.4m from two-story hipped form + photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001752 Murdock, Sabin S., House

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.0/3.0/2.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: front porch is modelled as solid walls with punched windows instead of slender square columns with lacy brackets (later partly enclosed), and paired narrow 1/1 facade windows become single wide windows
footprintProblem: too-small

Massing/roof: two-story hipped-roof house with hipped front porch and one-story hipped rear wing matches the photo. Openings/bays: central door with transom position and three upper facade windows are right in rhythm but not paired narrow sashes in pedimented dog-eared frames; side/rear 2/2 sash generic. Features: bracketed eaves, corner pilasters and steps present; porch columns/capitals/brackets absent. Materials/color: single clapboard wall misses the photo's dark upper / light lower two-tone siding and fieldstone foundation is not shown. Footprint fit: assumptive nearest score 33.5/dist 6.5 m, 67.1 m2 footprint truncated against porch plus rear wing (modelled plan extends beyond it).

Regression/detail check: stage-3 brackets/pilasters/chimney/steps add no irregular openings; silhouette correctly hipped with one chimney, no dormers invented.
