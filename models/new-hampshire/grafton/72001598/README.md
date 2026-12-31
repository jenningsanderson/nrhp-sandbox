---
nrhp_ref: 72001598
name: Canaan Meetinghouse
state: new-hampshire
county: grafton
city: Canaan
address: Canaan St.
gers_id: 301b989e-bc51-4f8e-8956-4397987490d1
overture_version: 2
status: finished
held_reason: null
lon: -72.04300573333333
lat: 43.6653028
eave_height_m: 7.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001598
sculpt: sculpt.py
anchor:
  lon: -72.04300573333333
  lat: 43.6653028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b6d210fabe0252c07f4b00fe29d54540eccec941bf0252c0a86851442bd545408b1645b4c20252c06eb2fcaf29d545400e6b2a8bc20252c09e503ef328d54540e932eb7bc30252c0df87838428d54540670fb402c30252c0bd5bb45b26d54540c6038019c20252c0282614c726d5454014b8d0f0c10252c01603da0c26d5454093a0095ebe0252c05df11eb127d54540e0de90a1be0252c0e516a9e628d545400a8fec00be0252c00ff27a3029d54540396fad40be0252c038e1b9522ad54540b6d210fabe0252c07f4b00fe29d54540
  bbox:
  - -72.0431814
  - 43.6652237
  - -72.0428469
  - 43.6653829
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001598 — Canaan Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1793-94 Federal meeting house 42x52 ft, posts 23 ft, originally porch each end 12 ft square, three entrances, 40-light windows; 1829 western porch stacked on eastern forming tower entrance with federal bell cupola, 1832 bell, 1894 clock. Photo viewed: white clapboard, 2 rows of tall multi-pane windows on long S side, square clock tower at E end with railed belfry and domed cupola, entrance porch below tower.

## Match decision

Confident by name despite NRHP point offset: 301b989e score 48.8, 65.1 m, 282.3 m2, OSM name 'Canaan Meeting House' (name-sim 0.95); rejected 2a405321 'Canaan Historical Museum'. Point error, not wrong building.
Chosen GERS `301b989e-bc51-4f8e-8956-4397987490d1` v2, score 48.8, dist 65.1 m,
area 282.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Canaan Meeting House.
Anchor = footprint ring vertex-mean (-72.04300573333333, 43.6653028), never the NRHP point
(-72.04306716699995, 43.664634611000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 18°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 17.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 72001598 Canaan Meetinghouse
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: South center door overlaps the regular two-row window rhythm; shift/remove the conflicting center sash.
footprintProblem: none
Long meetinghouse block, east square clock tower, railed belfry and domed cupola match the photo silhouette.
Two rows of tall multi-pane side windows are regular, but the south entrance collides with a center window.
Clock discs on three tower faces and entrance porch below tower are good detail.
Exact-name footprint outweighs the displaced NRHP point; west porch is included.
