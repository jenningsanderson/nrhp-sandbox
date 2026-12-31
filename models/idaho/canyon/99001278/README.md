---
nrhp_ref: '99001278'
name: Obendorf, George, Gothic Arch Truss Barn
state: idaho
county: canyon
city: Wilder
address: 24047 Batt Corner Rd.
gers_id: 4096115b-9bee-4bf8-a0c6-1e9f5c8dea66
overture_version: 1
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.922959
lat: 43.7204885
eave_height_m: 4.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001278
sculpt: sculpt.py
anchor:
  lon: -116.922959
  lat: 43.7204885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4d347e00f3b5dc0bea1f0d93adc454055302aa9133b5dc0ee258dd13adc45406d72f8a4133b5dc02503401537dc4540ec1516dc0f3b5dc0f67ea31d37dc4540d4d347e00f3b5dc0bea1f0d93adc4540
  bbox:
  - -116.923075
  - 43.720431
  - -116.922843
  - 43.720546
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001278 — Obendorf, George, Gothic Arch Truss Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

42x60ft Gothic-arch truss barn, front narrow elevation east, high lancet roof corrugated steel, novelty drop siding light in photos, high concrete foundation, single wooden ventilator middle ridge, east large hinged equipment door + smaller access door north + grain chute south, hay-mow sliding door flanked 4/4 sash, north/south small 2/2 sash series, rear two exit doors + two 4/4, external stair north. Photos east/SE/south/SW.

## Match decision

point-in-footprint, area234m2 = 42x60ft documented, outline 18.7x12.7m.
Anchor = footprint ring vertex-mean (-116.922959000, 43.720488500), never the NRHP point
(-116.92302166099995, 43.720497687000034). Overture 2026-12-16.0, GERS 4096115b-9bee-4bf8-a0c6-1e9f5c8dea66 v1,
score 90.0, dist 0.0m, area 234.2m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 90deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.3 m / total 9.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.83, 0.81, 0.75, 1], roof [0.56, 0.59, 0.61, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: ventilator/hay hood simplified; siding colour from B/W. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4.5/4/4/4/4.5 = 4.20
Verdict: PASS
Largest discrepancy: Ventilator/hay hood simplified; lancet arch, doors and sash otherwise match
footprintProblem: none
