---
nrhp_ref: '91001371'
name: Checotah MKT Depot
state: oklahoma
county: mcintosh
city: Checotah
address: Paul Carr Dr.
gers_id: a445a69a-d164-42af-9d03-bf253a281be1
overture_version: 2
status: finished
held_reason: null
lon: -95.53694085
lat: 35.47119625
eave_height_m: 4.1
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001371
sculpt: sculpt.py
anchor:
  lon: -95.53694085
  lat: 35.47119625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cad70a3f5de257c0da97c7f54abc4140d75dea315be257c0a5c1c82654bc4140ad79443b5de257c099277c5b55bc4140a0f364485fe257c0cdfd7a2a4cbc4140cad70a3f5de257c0da97c7f54abc4140
  bbox:
  - -95.5370656
  - 35.4710376
  - -95.5368161
  - 35.4713549
publishable: true
footprint_problem: none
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001371 — Checotah MKT Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Checotah MKT Depot 24x104 ft one-story balloon-frame wood siding, red ceramic tile side-gabled roof flared wide eaves 5.5-6 ft, Stick vernacular, west front door+2 windows, square projecting bay 5 windows, door+2 windows, freight wall 3 freight doors; east 2 freight doors, small windows, door, 3-window bay; drop siding over beveled siding, vertical trim, eave brackets, decorative north gable truss, freight docks both sides; moved building.

## Match decision

Chosen GERS `a445a69a-d164-42af-9d03-bf253a281be1` v2, score 90.0, dist 0.0 m,
area 395.6 m², sources OpenStreetMap, Microsoft ML Buildings.
point-in-footprint score 90.0 area 395.6 m2 33.1x12.0 m incl docks/bays vs 31.7x7.3 m body.
Anchor = footprint ring vertex-mean (-95.53694085, 35.47119625), never the NRHP point
(-95.53691838699996, 35.47122509500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.1×12.0 m block (centre offset -0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.1 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 91001371 Checotah MKT Depot
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: footprint 33.1x12.0m incl docks/bays vs 24x104ft body; Stick brackets, gable truss and siding changes are simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long one-story depot with red ceramic tile side-gabled roof, flared eaves, projecting bays, freight doors and docks matches evidence; point-in score 90. Openings rhythm coded both sides.
Regression/detail check: Freight/window openings regular, bays present, no spurious dormers/chimney/spire; signage absent.
