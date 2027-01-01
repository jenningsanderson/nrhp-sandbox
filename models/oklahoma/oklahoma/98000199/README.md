---
nrhp_ref: '98000199'
name: Milk Bottle Grocery
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2426 N. Classen Blvd.
gers_id: 72df0a9e-78e9-4d65-9e5f-5d32859028b2
overture_version: 1
status: finished
held_reason: null
lon: -97.53214698
lat: 35.49418665
eave_height_m: 4.5
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000199
sculpt: sculpt.py
anchor:
  lon: -97.53214698
  lat: 35.49418665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b77bb94f0e6258c00fa2105c40bf4140bd97b1570e6258c0ae31433e43bf4140e6e214c20f6258c007358d3743bf41400a4966f50e6258c0a9047a9741bf41404664b37e0e6258c086ec174740bf4140b77bb94f0e6258c00fa2105c40bf4140
  bbox:
  - -97.5322118
  - 35.4941491
  - -97.5321235
  - 35.4942396
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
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

# 98000199 — Milk Bottle Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story triangular Milk Bottle Grocery, smallest OKC triangle building, oversized milk-bottle advertising device on roof added c.1948; photo small brick store with white band/parapet, awning, tall white bottle with cap/label centred on roof.

## Match decision

Chosen GERS `72df0a9e-78e9-4d65-9e5f-5d32859028b2` v1, score 48.0, dist 11.3 m,
area 41.3 m², candidate name 'Milk Grocery', sources ['OpenStreetMap'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.53214698, 35.49418665), never the NRHP point
(-97.53226018199996, 35.49433311400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×8.0 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 1 front bays, 1 side bays, 1 floor(s), rect openings, centred entry.
3. Refinement: documented features (bottle,prism,canopy); sign lettering not modelled.

Heights eave 4.5 m / total 11 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 98000199 Milk Bottle Grocery
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: triangular store with oversized milk-bottle device reads clearly; bottle label/awning detail simplified, one window detached in render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story triangular Milk Bottle Grocery, smallest OKC triangle building, oversized milk-bottle advertising device on roof added c.1948; photo small brick store with white band/parapet, awning, tall white bottle with cap/label centred on roof. Model: 1. Massing: footprint-rooted 10.0×8.0 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 1 front bays, 1 side bays, 1 floor(s), rect openings, centred entry. 3. Refinement: documented features (bottle,prism,canopy); sign lettering not modelled. Match: score 48.0, dist 11.3 m, area 41.3 m², candidate name 'Milk Grocery', sources ['OpenStreetMap']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.53214698, 35.49418665), never the NRHP point (-97.53226018199996, 35.49433311400003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
