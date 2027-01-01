---
nrhp_ref: '97001152'
name: Wolverine Oil Company Drayage Barn
state: oklahoma
county: osage
city: Avant
address: OK 11, 3.5 mi. N of Avant
gers_id: c4aa0ede-bc57-44ca-a41d-b40770608128
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.07207102
lat: 36.543445
eave_height_m: 4.3
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001152
sculpt: sculpt.py
anchor:
  lon: -96.07207102
  lat: 36.543445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fef9111a9c0458c0443e9e4c9245424091966f229f0458c0528836b68d454240503750e09d0458c0835ac2908b454240bd9af2d79a0458c075102a2790454240fef9111a9c0458c0443e9e4c92454240
  bbox:
  - -96.0722128
  - 36.5433217
  - -96.0719509
  - 36.5435272
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001152 — Wolverine Oil Company Drayage Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Wolverine Oil Drayage Barn 1923, 40x80ft 40ft high masonry English gambrel roof, 16in thick 14ft high rough-cut ashlar random walls, galvanized metal roof over green shingles 2ft overhang exposed rafter tails, wood drop-siding gables (masonite covered), two hayloft doors west gable + third above, three east gable doors, 8ft ground door west with 9.5ft entry cover, original windows partly boarded.

## Match decision

Chosen GERS `c4aa0ede-bc57-44ca-a41d-b40770608128` v1, score 34.3, dist 5.7 m,
area 226.2 m², sources ['OpenStreetMap']. score 34.3 dist 5.7m area 226.2m2 extents 22.7x10.0m vs nomination 24.4x12.2m, margin 34.3.
Anchor = footprint ring vertex-mean (-96.07207102, 36.54344500), never the NRHP point
(-96.07195533899994, 36.543388109000034). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.7×11.0 m block on footprint axes
   (u at -136.9°, front at -v), roof form per evidence (gable_u).
2. Openings/features: bay rhythm (0 front / 5 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 4.3 m / total 12.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): hayloft door in front gable and entry cover; entry steps at central door. Addresses judge's largest discrepancy ("gambrel roof rendered as near-flat slab; hayloft doors and entry cover weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 97001152 Wolverine Oil Company Drayage Barn
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: gambrel roof rendered as near-flat slab; hayloft doors and entry cover weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Wolverine Oil Drayage Barn 1923, 40x80ft 40ft high masonry English gambrel roof, 16in thick 14ft high rough-cut ashlar random walls, galvanized metal roof over green shingles 2ft overhang exposed rafter tails, wood drop-siding gables (masonite covered), two hayloft doors west gable + third above, three east gable doors, 8ft ground door west with 9.5ft entry cover, original windows partly boarded. Model: 1. Massing: footprint-rooted 22.7×11.0 m block on footprint axes (u at -136.9°, front at -v), roof form per evidence (gable_u). 2. Openings/features: bay rhythm (0 front / 5 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in s Match: score 34.3, dist 5.7 m, area 226.2 m², sources ['OpenStreetMap']. score 34.3 dist 5.7m area 226.2m2 extents 22.7x10.0m vs nomination 24.4x12.2m, margin 34.3. Anchor = footprint ring vertex-mean (-96.07207102, 36.54344500), never the NRHP point (-96.07195533899994, 36.543388109000034). Identity: iden Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: gambrel roof rendered as near-flat slab; hayloft doors and entry cover weak
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds hayloft door in front gable and entry cover; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
