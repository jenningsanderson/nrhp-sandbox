---
nrhp_ref: 73002296
name: Felsengarten
state: new-hampshire
county: grafton
city: Bethlehem
address: SE of Bethlehem on Lewis Hill Rd.
gers_id: 4a1030e8-a5cb-41e8-b4ec-2ffadffb76be
overture_version: 2
status: finished
held_reason: null
lon: -71.7057595
lat: 44.2552751
eave_height_m: 6.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73002296
sculpt: sculpt.py
anchor:
  lon: -71.7057595
  lat: 44.2552751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cc13bead2aed51c0ee395563ae204640de640a8c2bed51c0126c5cffae20464090c18a532ded51c0fc83edcca9204640fcabc77d2bed51c080684183a8204640624cfa7b29ed51c0067c235fae204640e41071732aed51c05f65c80caf204640cc13bead2aed51c0ee395563ae204640
  bbox:
  - -71.7058915
  - 44.2551426
  - -71.705657
  - 44.2553421
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73002296 — Felsengarten

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1896-1900 eight-room house, Dutch-Colonial-reminiscent, entirely cedar-shingled, full native-rock basement, open porch (roof later snow-collapsed), 3 floors (2 small 3rd-floor bedrooms), picture window parlor. Photo: front+left sides facing north from south; steep shingled gambrel-like roof, shed dormer, two pale chimneys, 1-story hipped porch roof across front, round window in gable end, exposed basement windows.

## Match decision

Chosen top candidate: exact name 'Felsengarten', polygon-overlap 1.00, score 55 despite 71.6m NRHP-point distance (polygon record). Outline 22x10m long block with NE notch.
Chosen GERS `4a1030e8-a5cb-41e8-b4ec-2ffadffb76be` v2, score 55.0, dist 71.6 m,
area 209.2 m², name Felsengarten, sources OpenStreetMap, Microsoft ML Buildings.
Identity: confident (name-sim 1.00, polygon overlap, score 55).
Anchor = footprint ring vertex-mean (-71.7057595, 44.2552751), never the NRHP point
(-71.7049845324787, 44.25574587233622).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 64°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73002296 Felsengarten
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Steep gambrel-like shingled roof is modelled as a plain gable and the open porch as solid walls.
footprintProblem: none
Long shingled house, hipped front porch roof, shed dormer, round gable window and two pale chimneys are present.
Two regular window rows and picture window are plausible; porch opening is blocked by solid porch walls.
Cedar-shingle wall/roof palette and rock basement band fit the nomination.
Exact-name polygon footprint is confident despite NRHP point offset.
