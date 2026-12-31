---
nrhp_ref: '79000807'
name: United Presbyterian Church
state: idaho
county: oneida
city: Malad City
address: S. Main St.
gers_id: 87e427bd-86d6-4c07-bd50-3b4df42fc515
overture_version: 2
status: finished
held_reason: null
lon: -112.243491
lat: 42.186146
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000807
sculpt: sculpt.py
anchor:
  lon: -112.243491
  lat: 42.186146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a67b9dd4970f5cc076543541d4174540a67b9dd4970f5cc006499f56d117454097ac8a70930f5cc006499f56d117454097ac8a70930f5cc081cea44dd5174540de3eabcc940f5cc081cea44dd5174540de3eabcc940f5cc076543541d4174540a67b9dd4970f5cc076543541d4174540
  bbox:
  - -112.243642
  - 42.186076
  - -112.243374
  - 42.186197
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 79000807 — United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match (nearest <=25 m, score 33.8); awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1882 United Presbyterian brick chapel on stone foundation, basically rectangular, front-facing gables on centered enclosed outset east entry porch and on facade, small wing at left rear (north) with north-facing gable and exterior chimney making minimal L plan, red brick, simple geometric vergeboard trim, segmental arches of double-course header bricks on all openings, ridgebeam cross of recent vintage, new doors/entry steps. Photo 1 viewed: east gable front, entry porch center, tall segmental windows flanking, north wing left with chimney, cross at ridge.

## Match decision

Chosen 87e427bd corrected score 33.8, dist 6.2 m, area 241.7 m2, 22.1x13.4 m incl. north wing; nearest <=25 m assumptive flagged (score just below 34). REJECTED cf7b48e8 north (dist 18.0 m): point-in-footprint for 87001588 Oneida County Courthouse. Margin over next defensible candidate (17.8).
Chosen GERS `87e427bd-86d6-4c07-bd50-3b4df42fc515` v2, corrected score 33.8, dist 6.2 m,
area 241.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-112.243491, 42.186146), never the NRHP point
(-112.24361503399996, 42.186221067000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.0 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Vergeboard geometry simplified; wing openings from photo only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.
