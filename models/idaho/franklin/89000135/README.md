---
nrhp_ref: '89000135'
name: US Post Office--Preston Main
state: idaho
county: franklin
city: Preston
address: 55 E. Oneida St.
gers_id: 35ae8aad-c298-43c6-afe9-a46a513b7dba
overture_version: 1
status: finished
held_reason: null
lon: -111.875281875
lat: 42.09653615
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000135
sculpt: sculpt.py
anchor:
  lon: -111.875281875
  lat: 42.09653615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb82c87d06f85bc0af01b628580c45406aaa82ac02f85bc0cd76853e580c4540ff8062bf02f85bc05f1e7c725e0c4540f139668f06f85bc09aacf6555e0c4540bb82c87d06f85bc0af01b628580c4540
  bbox:
  - -111.8754004
  - 42.0964404
  - -111.8751632
  - 42.0966323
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

# 89000135 — US Post Office--Preston Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1940 Classical Revival one-story post office on raised basement, red brick American bond incl. basement, cast stone/limestone/wood detailing, south front flat symmetrical five flat-arched bays (centered entry, two 8/12 double-hung window bays each side, recessed brick panels below sills, cast-stone belt course and parapet coping, fluted pilasters + entablature at entry, seven-light transom, bronze lanterns, nine concrete steps with landing and iron railings, raised brass lettering not modelled), front roof hipped copper-clad, rear flat tar, east/west four window bays each (west niches filled), rear loading platform with marquee, square brick chimney at platform/main juncture east. Photo 1 (south-east) viewed.

## Match decision

Chosen 35ae8aad named 'Preston Main Post Office', corrected score 44.0, dist 8.8 m, area 401.7 m2, 19.6x21.2 m; margin over next candidate (7.8). REJECTED supplied-file top candidate dbe296d8 (bogus shifted distance; true dist 133.8 m).
Chosen GERS `35ae8aad-c298-43c6-afe9-a46a513b7dba` v1, corrected score 44.0, dist 8.8 m,
area 401.7 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-111.875281875, 42.09653615), never the NRHP point
(-111.87532218499996, 42.096362044000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.6 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Lettering/lanterns not modelled; loading platform simplified; copper patina approximated.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.
