---
nrhp_ref: '83001384'
name: Anderson House
state: delaware
county: new_castle
city: Newark
address: 50 W. Park Pl.
gers_id: 5ebf2894-8926-4d4d-8862-319617344554
overture_version: 2
status: finished
lon: -75.75612324285714
lat: 39.674989378571425
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001384
anchor:
  lon: -75.75612324285714
  lat: 39.674989378571425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a41af67b62f052c0fdef2d5162d64340ec843c2762f052c0e473dd4a65d64340c763062a63f052c025917d9065d643402d5a25fd62f052c0543df43867d6434009c6c1a563f052c0fb67bc6367d643406ebce07863f052c0891c6cfb68d6434032e312ec64f052c041e0377469d64340ccecf31865f052c083d5fd0868d64340f60f7dd264f052c095e4caea67d643402607472465f052c049af175465d6434073e60de665f052c0d292228d65d64340251bb4fc65f052c08b2e145564d643407933b44b65f052c03802a72d64d64340cc5f217365f052c0fd039b2963d64340a41af67b62f052c0fdef2d5162d64340
  bbox:
  - -75.7562248
  - 39.6748754
  - -75.7559908
  - 39.6750932
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 83001384 — Anderson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text: 'two and one half story L shaped structure with a gable roof and a five bay main facade'; west original 'random coursed ashlar', east half brick faced stucco; center entrance Doric pilasters, 'frame portico...semi-elliptical cornice and dentilled trim...two Doric columns'; 'slate covered roof has three gable dormers facing south and two interior parapet chimneys at east and west ends'; 6/1 sash; enclosed east porch flat roof, larger open west porch flat roof Doric columns; later text: 1806 3-bay stone + 1-story rear stone wing, 2-bay stuccoed brick east wing, post-1920 portico/porches/four pedimented dormers/1-story rear wing. Photos: SW facade (stone left, stucco right, portico), NW gable end with west porch+chimneys. Address in text 58 W. Park Pl. (index 50).

Match decision: Top candidate: exact name 'Anderson House', score 56.8, dist 8.2 m, area 273.8 m2. L footprint: south main block, NE notch, rear wing north, west porch protrusion.
Identity confidence: confident - exact name + L plan. Chosen GERS 5ebf2894-8926-4d4d-8862-319617344554 v2,
score 56.8, dist 8.2 m, area 273.8 m2,
Overture height 5.269999980926514, name 'Anderson House', evidence ['dist 8.2m', "name-sim 1.00 'Anderson House'"].
NRHP point [-75.75625351999997, 39.67510641700005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.75612324285714, 39.674989378571425), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 2.5-story 5-bay stone/stucco gable house, south dormers, Doric portico, west open porch, rear 1-story wing, parapet chimneys.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 6.6 m, total 10.2 m. Two-and-half-story: eave 6.6 m, slate gable ridge 10.2 m, dormers; Overture height 5.27 m below ridge.
Uncertainties: Stone vs stucco halves share one wall material; dormer count text says 3 south / 4 pedimented total - modelled 3 south +1 north; east enclosed porch merged into main east end.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ22 — 83001384 Anderson House

Final scores: 3.5/3.5/3.5/3.0/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Stone west half and stuccoed-brick east half share one taupe stone texture, and the enclosed east porch is merged invisibly into the main block.
footprintProblem: none

Justification: Massing/roof 3.5: 2.5-story L-plan, slate gable, rear 1-story wing and west porch match photos; roof span is asymmetric over the deeper west block. Openings/bays 3.5: 5-bay south facade is regular but centre door sits off-centre (t=0.45) and bay spacing is uneven. Features 3.5: three south dormers plus one north, parapet end chimneys, 2-column Doric portico and west porch present; dormers small, portico semi-ellipse approximated as slab. Materials/color 3.0: WALL stone palette [0.58,0.52,0.46], texture averages (142,126,111), slate roof baseColorFactor [0.32,0.34,0.38]; no stucco contrast for east half (wall has baseColorTexture, no baseColorFactor). Footprint fit 4.0: 273.8 m2 L footprint with NE notch and rear wing fits documented plan.

Identity: Confident: exact Overture name 'Anderson House', 8.2 m distance, L-plan and dormer/porch evidence converge.
