---
nrhp_ref: '80002083'
name: Williams, C. E., House
state: minnesota
county: kanabec
city: Mora
address: 206 E. Maple Ave.
gers_id: 3681e01a-86d7-462b-9fe9-738dcdea5a6a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 17.2m score22.8'
lon: -93.29527359
lat: 45.87819624
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002083
sculpt: sculpt.py
anchor:
  lon: -93.29527359
  lat: 45.87819624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000968b42dce65257c00cb9084268f04640fb0e3455e65257c08f3b003d68f04640e9e85d61e65257c0d21c59f965f046406281542fe45257c01fe8b2e265f04640c78e7c14e45257c0b11f18f66af046405b5f24b4e55257c05217df066bf04640025cdabae55257c06bbb09be69f04640c50fdfd3e65257c08e35c8c969f04640968b42dce65257c00cb9084268f04640
  bbox:
  - -93.2953406
  - 45.8781093
  - -93.2951709
  - 45.8782662
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 17.2m score22.8'
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002083 — Williams, C. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1902 two-and-one-half story frame Queen Anne, brick foundation, irregular plan; intersecting gable roofs SE corner, shed dormer north, two-story protruding bay + polygonal turret with six-sided conical roof west side; two brick chimneys; 1.5-story gable rear section; bargeboards on two main gables, fish-scale shingles principal gable, fanlight front gable; wrap-around porch 1909 Doric columns, screened enclosure; narrow clapboard painted yellow, white trim; 1/1 double-hung, five six-light pivoted turret windows. Inventory form description read; photo looking NE viewed.

## Match decision

Chosen GERS `3681e01a-86d7-462b-9fe9-738dcdea5a6a` v2, score 22.8, dist 17.2 m,
area 180.2 m², sources OpenStreetMap, Microsoft ML Buildings. Assumptive nearest: score 22.8, dist 17.2m, 180.2m2 notched outline 13.2x17.3m fitting irregular Queen Anne+porch; 601m2 neighbour rejected oversize. Identity held flag.
Anchor = footprint ring vertex-mean (-93.29527359, 45.87819624), never the NRHP point
(-93.29543857099998, 45.87798495800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -1.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

Yellow clapboard massing, SE intersecting gables, west turret cone + bay, screened wrap porch south/east with Doric columns, fanlight, chimneys, shed dormer north. Heights eave 6.8 m / total 10.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 80002083 Williams, C. E., House

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2.5/2.0/2.5/3.0/3.0 = 2.60
Verdict: HELD
Largest discrepancy: Screened wrap-around porch and SE intersecting front gable with fanlight/fish-scale shingles do not read: porch is an open slab on posts and fanlight floats on a plain wall under a hip-like roof.
footprintProblem: unsure-match

Evidence: 1902 two-and-one-half-storey Queen Anne, irregular plan, intersecting SE gables, north shed dormer, two-storey bay + polygonal west turret with six-sided conical roof, two brick chimneys, bargeboards, fish-scale principal gable, fanlight, 1909 Doric wrap porch with screened enclosure, yellow clapboard/white trim, 1/1 sash and five six-light turret windows; NE photo shows screened porch and prominent front gable.
Massing/roof: turret cone and chimneys present, but main roof reads as a single hip mass and front gable is absent in render.
Openings/bays: sparse X-triangulated windows, turret six-light windows not legible, door/bay rhythm weak.
Features: porch columns present but screening, steps and enclosure missing; fish-scale band and fanlight are flat/floating details, bargeboards absent.
Materials/colour: yellow/white/dark roof directionally right, yellow reads tan in render.
Footprint fit: assumptive nearest 180.2 m2 notched outline at 17.2 m, score 22.8; size/plan converge but identity unproven, hence unsure-match. Porch extends beyond footprint unverified.
Regression/detail check: regular windows become irregular in render; turret cone correct silhouette type, dormer/chimneys present, no signage. Restore front gable and screened porch first.
