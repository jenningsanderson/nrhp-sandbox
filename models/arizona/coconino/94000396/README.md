---
nrhp_ref: '94000396'
name: Eldredge, Dean, Museum
state: arizona
county: coconino
city: Flagstaff
address: 3404 E. US 66
gers_id: 50f73e08-c951-42d8-a08f-218e4a2a7c07
overture_version: 3
status: finished
held_reason: null
lon: -111.59962411
lat: 35.21416065
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000396.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000396.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000396
sculpt: sculpt.py
anchor:
  lon: -111.59962411
  lat: 35.21416065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000017b435c75ee65bc0b2dd98f9699b4140cf5d5cf45fe65bc010da61026d9b4140340cc45760e65bc08dcd339b6c9b414069da6a7b60e65bc0811f7af76c9b4140514aad9c62e65bc03a79ecc26a9b414086bc2f7862e65bc01da8f8646a9b4140740987de62e65bc0479d6ffa699b41408721286d60e65bc044824ead639b4140ac730cc85ee65bc097a88361659b41407d0cb1555de65bc048a9dfe0669b4140470ac09a5ee65bc01747e5266a9b414017b435c75ee65bc0b2dd98f9699b4140
  bbox:
  - -111.5997845
  - 35.2139794
  - -111.5994467
  - 35.2142642
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000396 — Eldredge, Dean, Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (text+photos)

Section 7 + photos viewed: Dean Eldredge Museum / Museum Club, 72x42 ft 2-story Midland Revival log house, ponderosa logs 12-16in, medium-pitch roof ridge rock chimney, full-width 1-story Tidewater porch south (enclosed c.1946, split-timber facade, triangular pediment), forked ponderosa entrance arch, orange sign THE MUSEUM CLUB above 2nd-story windows, four 4/1 casements 2nd front, two 3/1 each side, garage east rear c.1946.

## Match decision

Chosen GERS `50f73e08-c951-42d8-a08f-218e4a2a7c07` v3, score 90.0, dist 0.0 m,
area 518.2 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name Museum Club.
Point-in-footprint score 90, name 'Museum Club', area 518.2 m2 vs 72x42 ft (281 m2): footprint includes porch+garage/additions, modelled main+porch within it.
Identity: identity confident; footprint merged porch/garage.
Anchor = footprint ring vertex-mean (-111.59962411, 35.21416065), never the NRHP point
(-111.59951165099994, 35.214090275000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -57.46°,
   u -10.3..16.5 m, v -11.6..8.6 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.

Palette wall [0.42, 0.3, 0.2, 1] / roof [0.3, 0.27, 0.24, 1] / accent [0.85, 0.42, 0.12, 1], texture clapboard —
from evidence materials, not generic tan. Heights eave 6.2 m / total
8.8 m. Eave 6.2/total 8.8 m two-story log house + photo; Overture 4.62 m rejected.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 94000396 Eldredge, Dean, Museum

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 4/4/3.5/3/3 = 3.50
Verdict: PASS
Largest discrepancy: merged footprint includes porch/garage/additions (518.2 m2 vs 72x42 ft main block) and the garage is omitted; orange accent is reused for the rock chimney
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + historic photos: 2-story Midland Revival ponderosa-log house 72x42 ft, medium-pitch roof, ridge rock chimney, full-width 1-story enclosed Tidewater porch with triangular pediment, forked ponderosa entrance arch, orange THE MUSEUM CLUB sign above second-story windows, four 4/1 casements on the front and two 3/1 each side. Main/porch dimensions, window counts, sign band (lettering not modelled) and arch legs are correct; clapboard texture does not read as large logs, pediment is only a shed slope, and chimney material is wrong.

Regression/detail: front/side casement counts exact and regular; sign band present without fake lettering, chimney present but mis-coloured.
