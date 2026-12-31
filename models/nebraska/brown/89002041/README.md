---
nrhp_ref: '89002041'
name: Miller Hotel
state: nebraska
county: brown
city: Long Pine
address: 197 W. Third St.
gers_id: 3d32d4cd-f424-42b2-86dd-adce1dd0c198
overture_version: 4
status: held
held_reason: score34.1 margin6.9, size convergence noted
lon: -99.7019144
lat: 42.53401837
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002041
sculpt: sculpt.py
anchor:
  lon: -99.7019144
  lat: 42.53401837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004c0f54d7ebec58c0597be9375d444540b61b333fedec58c0cac0012d5d44454004e78c28edec58c0dfe7aedb564445407604cb6cebec58c02de11ae956444540407b3f7febec58c0b30ea2105c444540645122d3ebec58c0f5cf1d0e5c4445404c0f54d7ebec58c0597be9375d444540
  bbox:
  - -99.7019804
  - 42.5339007
  - -99.7018692
  - 42.5340948
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: score34.1 margin6.9, size convergence noted
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002041 — Miller Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1895 two-story frame Queen Anne dwelling (~30x30 ft) converted 1914 with two-story gable-roofed ten-room wing to south (36x26 ft); north facade open first-floor porch with low-hipped roof and three wooden posts, eight-sided two-story tower with multi-sided roof at NW corner, low-hipped main roof, attic dormers east/west, one-story shed addition SW. Photos 1-2 viewed (north/east, west/south). White clapboard.

## Match decision

Chosen score 34.1, dist 5.9 m, area 179.6 m2; nomination plan ~83.6+87.0=170.6 m2 converges, rejecting 122.5 m2 neighbour (score 27.2) as too small for house+wing. Margin only 6.9 so identity flagged in held_reason, but size/shape (21.4 m N-S L) fit house+wing.
Chosen GERS `3d32d4cd-f424-42b2-86dd-adce1dd0c198` v4, score 34.1, dist 5.9 m,
area 179.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-99.70191440, 42.53401837), never the NRHP point
(-99.70180038399997, 42.533887470000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.1×21.5 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.8 m from nomination form, story count and
photo proportion. Wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.36, 0.34, 1], accent [0.25, 0.28, 0.3, 1], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 89002041

Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: porch roof is a flat slab, not the documented low-hipped porch roof, and tower fenestration is only approximated on one face
footprintProblem: unsure-match

Independent judge ne1-0 (did not sculpt). Evidence: nomination Section 7 + Photos 1-2 in cache-ne1-0; render-89002041.png.
Massing/roof: two-story north house + gable-roofed south wing and octagonal NW tower with multi-sided conical roof read correctly against photo 1. Openings: regular two-story bay rhythm on E/W and north facade; wing rhythm is inferred and tower windows sparse. Features: three-post north porch, E/W attic dormers and chimney present; porch slab and missing shed addition are simplifications. Materials: white clapboard palette correct (render wash muted). Footprint: 179.6 m2 converges with documented ~170.6 m2 house+wing and 21.4 m N-S L, but score 34.1/margin 6.9 over 122.5 m2 neighbour leaves identity flagged, not proven.
Regression/detail: windows regular, no invented ornament; silhouette tower (not spire) correct, dormers present, no signage expected.
