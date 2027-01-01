---
nrhp_ref: '82002422'
name: Calhoun Depot
state: georgia
county: gordon
city: Calhoun
address: Between Court and Oothcalooga Sts.
gers_id: 4fdcfb65-c061-4521-9b61-5e2ec003e6fb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.95316695
lat: 34.50194685
eave_height_m: 5.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002422
sculpt: sculpt.py
anchor:
  lon: -84.95316695
  lat: 34.50194685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e93697d1fe3c55c06bac0eca454041406a6803b0013d55c02fa8ca5246404140c396c393023d55c01e68aacc39404140b3aa6faaff3c55c05a6cee4339404140e93697d1fe3c55c06bac0eca45404140
  bbox:
  - -84.9532823
  - 34.5017476
  - -84.9530529
  - 34.5021461
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002422 — Calhoun Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2/2/3/4 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1852-53 one-story brick depot (painted from original red brick), passenger + freight, brick corner/interval piers, indented brick arches for freight entrances, flat stone lintels, rebuilt ticket window with two Queen Anne windows, overhanging flat roof with tongue-and-groove soffit and no brackets, loading platform mainly track side + small street platform, stone foundation, large sliding freight doors on three sides. Photo 1 track side viewed.

## Match decision

Chosen score 111.7 point-in-footprint, name-sim 0.87 'The Calhoun Depot', dist 0, area 692.5m2, margin 98.6. Rectangle 42.6x16.4m.
Chosen GERS `4fdcfb65-c061-4521-9b61-5e2ec003e6fb` v1, score 111.7, dist 0.0 m,
area 692.5 m², Overture height 8.2, sources ['OpenStreetMap', 'USGS Lidar'].
Identity confidence: confident name+point.
Anchor = footprint ring vertex-mean (-84.95316695, 34.50194685), never the NRHP point [-84.95322620599995, 34.50186553800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 83.6°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): corner/interval brick piers made proud with trim caps (incl. end piers), indented freight arches (wall-material arch surrounds) with large sliding doors on both long sides and end, Queen Anne ticket-window pair with flat stone lintels added.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: painted-brick colour approximate; freight doors on three sides per text, fourth side passenger openings as before.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 82002422 (Georgia j-ga12, independent judge, local only)

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: brick piers, indented freight arches and large sliding freight doors are absent, leaving a squat slab with sparse openings
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Long one-story depot mass (42.6x16.4 m), overhanging flat roof and track-side loading platform read against Photo 1. Passenger/freight division, rebuilt ticket window with Queen Anne windows, flat stone lintels, stone foundation and freight doors on three sides do not read; painted-brick colour approximate as flagged. Point-in-footprint named match (111.7, name-sim 0.87) is secure.
Regression/detail check: Openings regular but sparse; no signage/brackets invented (documented none). Add piers/arches/freight doors at surveyed rhythm.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Brick piers, indented freight arches and sliding doors are now modelled, but only part of the freight/passenger rhythm reads — the right long facade is blank/clipped under a dominant flat roof slab.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (one-story brick depot, brick piers at corners/intervals, indented brick arches for freight entrances, flat stone lintels, rebuilt ticket window with two Queen Anne windows, overhanging flat roof without brackets, loading platform mainly track side, stone foundation, large sliding freight doors on three sides, painted brick) and viewed Photo 1. Fresh render /tmp/rj-ga12/82002422-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — long one-story mass (42.6x16.4 m), overhanging flat roof and platform read; roof slab dominates. Openings/bays 2 — freight doors/arches read at left/centre, ticket/passenger openings small, right facade blank or clipped by wall triangulation. Features 3 — proud piers with caps, arch surrounds, sliding doors, Queen Anne pair/lintels and platform present; stone foundation token. Materials/color 3 — painted-brick colour approximate as flagged. Footprint fit 4 — point-in-footprint named match (111.7, name-sim 0.87) secure.
Regression/detail check: Openings regular where visible, no brackets/signage invented (documented none). Next fix: make freight doors on three sides and passenger/ticket rhythm render across the full long elevations; reduce roof-slab dominance.
