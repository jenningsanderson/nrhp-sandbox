---
nrhp_ref: '85002111'
name: Misty Vale
state: delaware
county: new_castle
city: Odessa
address: Rt. 423
gers_id: ef7e7678-4add-4fe8-92cd-9d592ca1a314
overture_version: 2
status: finished
lon: -75.63934363333334
lat: 39.4888897
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002111
anchor:
  lon: -75.63934363333334
  lat: 39.4888897
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000017d4b7cce9e852c03ef1f7e692be434012e96d22e9e852c0360eab2e96be43403a45a22bece852c0ac527aa697be43404bdb0940ede852c0eb3a545392be43409af4520cebe852c0f702b34291be43408e4935a2eae852c0c1fd254e93be434017d4b7cce9e852c03ef1f7e692be4340
  bbox:
  - -75.6394806
  - 39.488808
  - -75.6392294
  - 39.489003
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002111 — Misty Vale

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"two-and-one-half story, five-bay frame, cross-gable roof house"; "frame, three-bay, gable-roofed wing sits parallel to the main block"; "hipped-roof, frame addition to the east"; "one-story, six-by-four bay, wraparound porch ... on the north and east facades"; "two pedimented ... dormers on the southern facade of the rear wing" (Sec.7). Photos pp.1,3 viewed.

Identity confidence: confident — exact name + published coordinates match named footprint; NRHP point offset 125 m. Chosen GERS ef7e7678-4add-4fe8-92cd-9d592ca1a314 v2,
score 25.0, dist 125.0 m, area 283.1 m2,
Overture height 5.07301664352417, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Misty Vale',
evidence ["name-sim 1.00 'Misty Vale'"]. Top candidate was d926779e-f646-49ea-85df-a0cabd69da16 score 35.5,
dist 4.5 m, area 193.5 m2, name None.
NRHP point [-75.63859014799993, 39.489971980000064] (never the anchor).
Anchor = footprint ring vertex-mean (-75.63934363333334, 39.4888897), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: Cross-gable main block + parallel south wing + east hip addition + wraparound porch filling L footprint.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.6 m. 2.5-story cross-gable main block eave 6.0/cross ridge 9.6 m from Photos pp.1,3; Overture height 5.07 m below ridge.
Uncertainties: Porch screening as band approx.; cross-gable position from Photo p.1; east addition/porch split inferred; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

Final scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Cross-gable/main-roof bulk and the solid dark porch-screening slab read heavier than the light screened wraparound porch in Photo p.1.
footprintProblem: none

Separate critical judge NJ27; did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py to judge-scratch-NJ27 and compared with cache-NC27 Photos pp.1,3 and Section 7.
Justification: Massing/roof 3.5 — 2.5-story cross-gable main block, parallel south wing and low east hipped addition match the documented composition; intersecting roofs are bulky. Openings/bays 3.5 — five-bay north rhythm with double-leaf centre door and arched cross-gable attic window; photo shows three full upper windows plus two small ones, so regularity is slightly over-tidied. Features 3.5 — wraparound porch roof/posts/screening, two south-wing pedimented dormers and three chimneys present. Materials/color 4.0 — palette WALL white siding [0.93,0.92,0.88] with dark composition roof and dark porch screening matches photos. Footprint fit 3.5 — L-plan named footprint accommodates main+parallel wing; porch/east-addition split inferred.
Identity: confident — exact Overture name 'Misty Vale' and published coordinates match; nearer unnamed candidate rightly rejected. Silhouette check: cross gable and chimney placement are correct in kind, no statue/spire-type detail error.
