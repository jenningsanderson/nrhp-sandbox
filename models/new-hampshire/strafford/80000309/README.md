---
nrhp_ref: 80000309
name: William Hale House
state: new-hampshire
county: strafford
city: Dover
address: 5 Hale St.
gers_id: 29b5b455-a72d-49ba-9b14-4ed0b721497d
overture_version: 1
status: finished
lon: -70.8747467
lat: 43.1932581
eave_height_m: 9.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000309
sculpt: sculpt.py
anchor:
  lon: -70.8747467
  lat: 43.1932581
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a950dd5cfcb751c06bba9ee8ba98454092a4b5b3f9b751c0ac47d04ebc984540807b4386fab751c0331f6ba1bf984540a2009bbdfdb751c034f790f0bd984540b4290debfcb751c0ac1ff69dba984540a950dd5cfcb751c06bba9ee8ba984540
  bbox:
  - -70.8748621
  - 43.1931951
  - -70.8746156
  - 43.1933481
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000309 — William Hale House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular 3-story frame, narrow clapboards, stringcourses between stories, 3 bays by 5, 36x48 ft, low-pitched hipped roof, north front central portico (2 fluted Roman Doric columns + pilasters, arched door, fanlight, sidelights), 6/6 sash 1st/2nd, 3/3 half-size 3rd, louvered shutters, east side door with dentil/triglyph entablature, modillion+d dentil cornice, 3 flared chimney stacks (both ends + rear center). Photo viewed: white clapboard, dark shutters, portico, end chimneys.

## Match decision

Top candidate score 47.1, name 'William Hale House', dist 36.0 m, area 200.1 m2 (footprint larger than 36x48 ft main block, includes portico/ell); score>=34 with margin, confident.
Anchor = footprint ring vertex-mean (-70.8747467, 43.1932581), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 19.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 9.0 m / total 10.6 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000309 William Hale House
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: East side door with triglyph entablature and louvered shutters are missing; add both and reconcile chimney tops with total height.
footprintProblem: too-big
Three-storey clapboard block, low hip roof, stringcourses and five-bay north front with portico match Section 7.
Half-size third-storey windows and 3-bay sides are regular and correctly scaled.
Portico is a flat slab on two columns, lacking pilasters/fanlight detail.
Footprint is larger than 36x48-ft main block, apparently including portico/ell, so fit is only adequate.
