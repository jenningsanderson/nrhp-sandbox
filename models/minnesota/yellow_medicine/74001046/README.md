---
nrhp_ref: '74001046'
name: Volstead, Andrew John, House
state: minnesota
county: yellow_medicine
city: Granite Falls
address: 163 9th Ave.
gers_id: 497afc9d-33b8-4150-b70a-d269f68eadcf
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: named OSM footprint chosen over point-in ML
  candidate; judge accepted named identity'
lon: -95.53998227
lat: 44.8092004
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001046
sculpt: sculpt.py
anchor:
  lon: -95.53998227
  lat: 44.8092004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f1a19f0491e257c0b52792f9916746407bbc900e8fe257c07ae1ce8591674640d57abfd18ee257c0a9177c9a9367464017cca9ae8de257c02639605793674640dbb3f85e8de257c01e9eca0e966746400f481d7890e257c0ddc2a9c596674640f1a19f0491e257c0b52792f991674640
  bbox:
  - -95.5401012
  - 44.8091285
  - -95.5398786
  - 44.8092887
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: named OSM footprint chosen over point-in
    ML candidate; judge accepted named identity'
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001046 — Volstead, Andrew John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1878 two-story white-painted frame house, north-facing, stone foundation, L-shaped gabled-hip roof; projecting two-story hip-roofed stair tower near center of front with single round-arched plate-glass window; two-tier veranda east of tower across front and halfway along east side (lower screened/open, upper enclosed panels + four-light windows); screened rear porch; 1/1 sash in white surrounds; pair of one-story hip-roofed hexagonal bays at NW corner (north+west); irregular single-light shed dormers; brick chimney in photos. NPS Text Section 7 read, Photos viewed (east/front and north/west).

## Match decision

Chosen GERS `497afc9d-33b8-4150-b70a-d269f68eadcf` v2, score 26.1, dist 30.3 m,
area 210.1 m², sources OpenStreetMap, Microsoft ML Buildings. EXPLICIT REJECTION of nearest/point-in candidate eb4ea00a (score 90, 134.5m2, ML-only hexagon 30m east): chosen candidate is named "Andrew John Volstead House" in OSM, 210.1m2, L-notched outline fitting tower+veranda plan; name+size+plan convergence outweighs NRHP point offset (30.3m). Identity flagged held for judge.
Anchor = footprint ring vertex-mean (-95.53998227, 44.80920040), never the NRHP point
(-95.53952904899995, 44.80911152900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -9.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

Main block + steep hip stair tower (front/north, +v), two-tier east veranda, NW hexagonal bays, shed dormers, chimney. Heights from photo proportion (tower total 10.2m). Heights eave 6.4 m / total 10.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 74001046 Volstead, Andrew John, House

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2.0/2.0/2.0/3.0/3.0 = 2.40
Verdict: HELD
Largest discrepancy: Steep L-shaped gabled-hip roof and open two-tier east veranda read in render as a near-flat dark slab over a solid block; stair tower is not legible as the projecting front-centre tower with round-arched plate glass.
footprintProblem: none

Evidence: 1878 two-storey white frame house, stone foundation, projecting hip-roofed stair tower near centre of north front, two-tier veranda east of tower wrapping east side, paired one-storey hexagonal NW bays, 1/1 sash, shed dormers, brick chimney (Section 7 + east/front and north/west photos).
Massing/roof: two-storey volume and tower height are in range, but roof planes collapse visually to a flat slab and the gabled-hip breaks in the photos are absent.
Openings/bays: regular sash rhythm is coded, yet render shows sparse X-triangulated windows and the tower's single tall round-arched window does not read.
Features: veranda tiers are a solid walled block with band, not lower open/screened + upper enclosed tiers; hexagonal bays and rear screened porch are not identifiable in render.
Materials/colour: white walls/dark roof/stone plinth broadly right; trim contrast weak.
Footprint fit: named OSM footprint (210.1 m2) plausibly outweighs the 30.3 m NRHP-point offset and point-in ML neighbour; identity accepted, but rectangular sub-blocks overfill the L-notched outline.
Regression/detail check: window regularity in code is undermined by diagonal wall/window triangulation in render; dormer and chimney present, no statue/spire confusion, signage n/a. Fix roof pitch/planes and open veranda tiers first.
