---
nrhp_ref: '91001717'
name: Franklin Co-operative Mercantile Institution
state: idaho
county: franklin
city: Franklin
address: 113 E. Main St.
gers_id: d5d86134-ab17-4fa3-be85-4a475d031089
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity unresolved east-vs-west of Relic Hall; nominations
  contradict, parcel verification owed
lon: -111.80065175
lat: 42.0173695
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001717.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001717.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001717
sculpt: sculpt.py
anchor:
  lon: -111.80065175
  lat: 42.0173695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008dcf64ff3cf35bc02bc0779b370245408dcf64ff3cf35bc07db262b83a024540982f2fc03ef35bc07db262b83a02454081ed60c43ef35bc02bc0779b370245408dcf64ff3cf35bc02bc0779b37024540
  bbox:
  - -111.800706
  - 42.017322
  - -111.800598
  - 42.017417
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity unresolved east-vs-west of Relic Hall; nominations
    contradict, parcel verification owed
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001717 — Franklin Co-operative Mercantile Institution

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match (nearest defensible <=25 m after rejecting Relic Hall footprint); awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1870 two-story stone store, about 30x20 ft, rectangular, no wings/porches, south front symmetrical three bays (centered double doors, 1/1 sash each side, two covered windows above), curvilinear false front with outset stone coping masking low-pitch gable roof, rusticated stone front with quoins, cream plaster over stone sides/rear, wood-shingle roof with exposed rafters, no chimney, rear/west doorways walled in, one 6/6 window east, covered windows rear/west second floor, beehive/eye sign and storefront sign (lettering not modelled). Photo 1 (south front, east side visible) viewed.

## Match decision

REJECTED top candidate d2857e25 'Franklin Relic Hall' (dist 3.2 m, corrected score 36.8): that is 00001627, named and 70x40 ft log hall. Chosen d5d86134 immediately east of Relic Hall (113 E. Main vs Relic 111 E. Main, numbering eastward), corrected score 29.9, dist 10.1 m, area 93.4 m2, 8.9x10.5 m vs nomination 20 ft front x 30 ft deep (6.1x9.1 m) - depth/width ratio and address order converge; nearest defensible <=25 m, assumptive flagged. Relic nomination's 'immediately to the west' contradicts the address order and footprint ratio (west candidate 88ddfa7d is 13.7 wide x 9.3 deep, wrong ratio); flagged for judge.
Chosen GERS `d5d86134-ab17-4fa3-be85-4a475d031089` v1, corrected score 29.9, dist 10.1 m,
area 93.4 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-111.80065175, 42.0173695), never the NRHP point
(-111.80080504499995, 42.01746945900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: False-front curve approximated with stepped parapet; sign lettering/beehive not modelled; covered windows shown as sash.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: historic block rebuilt at documented 20x30 ft (6.1x9.1 m) scale inset in the outline; curvilinear false front now five stepped courses with outset coping following the curve; cream-plaster sides/rear (stone front only); east side reduced to the one documented 6/6 window, covered/walled openings shown plain. IDENTITY STILL UNRESOLVED, kept flagged unsure-match: nomination address 113 E. Main vs Relic Hall 111 E. Main and footprint depth/width ratio favour the chosen east candidate d5d86134, but Relic Hall Section 7 states the Mercantile sits 'immediately to the west' of the Relic Hall, while the Relic history section states its parcel was 'immediately to the west of the Mercantile building' -- the two nominations contradict each other; boundary descriptions (Mercantile: SW corner of lot 3, block 16, thence N/E/S/W 5 rods; Relic: 5 rods east of SW corner of block 16, thence E/N/W/S 5 rods) do not fix lot 3's position within block 16, so parcel evidence in the nominations cannot resolve east-vs-west. East footprint retained as the nearer/ratio-fitting candidate, NOT asserted as verified; needs parcel/address verification against the Franklin town plat.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
