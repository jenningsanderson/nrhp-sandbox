---
nrhp_ref: 87000818
name: Endicott Hotel
state: new-hampshire
county: merrimack
city: Concord
address: 1--3 S. Main St.
gers_id: 05ee58b6-b303-4cff-bb68-955ba616c3cc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.5352291
lat: 43.2041295
eave_height_m: 15.0
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000818
sculpt: sculpt.py
anchor:
  lon: -71.5352291
  lat: 43.2041295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c981f6e3de251c0e17f8692249a454071b1fdbf45e251c02405bb06229a4540ef1a99ec44e251c039f81d1e1d9a45409f9916ab3ce251c0610f37f11f9a45404c981f6e3de251c0e17f8692249a4540
  bbox:
  - -71.5355072
  - 43.2040136
  - -71.5349529
  - 43.2042411
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000818 — Endicott Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1892-94 four-story red brick hotel/block, flat roof+parapet, long E-W, west Main St facade with NW circular oriel tower (2nd-4th story + blank 5th + bellcap), paired central bays, arched double window+balcony, 3-sided projecting bay; north 14 bays with 3 projecting bays, pilasters, marble stringcourses/keystones; south 11 bays, east 4; ground storefronts. Photos viewed west/south.

## Match decision

Chosen 05ee58b6 score115 dist0 point-in-footprint name-sim 1.00 'Endicott Hotel' area690.3m2 42.2x17.1m; confident. Rejected 229559fe Hotel Concord south.
Anchor = footprint ring vertex-mean (-71.5352291, 43.2041295), never the NRHP point (-71.53539026399994, 43.204071568000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.2x17.1 m frame (u at 13.1 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 15.0 m / total 18.6 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge HELD 2.80): NW circular oriel tower and bellcap recolored white (trim), north/west projecting bays recolored white with bay-front windows added; five invented roof chimneys removed; pilasters capped below parapet; balcony slab+rail added under west arched window with keystone, plus north keystones; brick deepened from tan.

## Judge reviews

# Judge review — 87000818 Endicott Hotel
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/3/2/2/4 = 2.80
Verdict: HELD
Largest discrepancy: Rebuild the west front identity: white circular oriel tower with bellcap, white projecting bays and arched balcony window; remove invented roof chimneys/pilasters poking above parapet.
footprintProblem: none
Section 7/photos: 4-story red-brick E-W block, flat roof/parapet, NW circular oriel (blank 5th story, bellcap), paired central bays, arched double window+balcony, 3-sided projecting bay, north 14 bays/3 projecting bays, marble stringcourses.
Model has long flat mass, bay counts per elevation and stringcourse bands, but render reads as a plain tan slab; oriel/bays are brick-colored, not the photos' white features.
Five invented chimneys and pilaster boxes rising above the parapet are silhouette regressions; balcony/keystones absent.
Identity confident by name+point-in-footprint; projecting bays overhang footprint slightly.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: West facade still a generic regular 7-bay grid; rebuild paired central bays, oriel fenestration and storefront composition per photos.
footprintProblem: none
Improvement vs prior 2.80: white circular oriel/bellcap and white projecting bays, balcony+keystones added, invented roof chimneys removed, pilasters capped below parapet, brick deepened; no silhouette regression vs stage 3.
Features now carry the identity, but openings/massing remain slab-like and trim renders cream rather than white.
Just below pass bar on massing/openings/materials.
