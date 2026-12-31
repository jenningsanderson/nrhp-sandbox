---
nrhp_ref: '78001058'
name: Swanger Hall
state: idaho
county: cassia
city: Albion
address: Albion State Normal School campus
gers_id: 7eec59f3-8f9a-4b54-bc89-8bba300b6ad2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.583621275
lat: 42.413195862
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001058
sculpt: sculpt.py
anchor:
  lon: -113.583621275
  lat: 42.413195862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007a8f334d58655cc065016e71e8344540c5c14aaa5b655cc02a73f38de8344540a1759ec25b655cc0e6965643e2344540e9f989b95a655cc0151bf33ae2344540a8380ebc5a655cc057f61384e1344540f060d56a59655cc0c83b2c79e13445403222516859655cc0f1a0342fe23445405643876558655cc02125d126e23445407a8f334d58655cc065016e71e8344540
  bbox:
  - -113.5837256
  - 42.4131309
  - -113.5835145
  - 42.413347
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001058 — Swanger Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1893-94 Swanger Hall, modest vernacular two-story local basaltic lava rock, hipped roof with overhanging eaves, three bays wide and four bays deep, centered inset doorway with three-light transom, all other bays 2x2 double-hung sash wood frame, lava rock segmental arches over all openings, cupola lost, second-story door added above main door. Photo caption: front and side from southwest; photo viewed (south front door left, four-bay side right, ivy).

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 374.2 m2, 17.3x23.9 m incl. south entry protrusion; margin over next candidate (8.0).
Chosen GERS `7eec59f3-8f9a-4b54-bc89-8bba300b6ad2` v4, corrected score 90.0, dist 0.0 m,
area 374.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-113.583621275, 42.413195862), never the NRHP point
(-113.58364978499998, 42.41317529300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.2 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Cupola not modelled (lost); ivy not modelled; rear openings follow bay rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: hall rebuilt at modest historic scale (10.5x14.0 m, 3x4 bays at ~3.5 m) inset in the 374 m2 outline instead of a 17.3x21.4 m block; invented projecting south entry block removed -- centered inset doorway with transom and flush second-storey door above; strongly arched windows replaced with rectangular 2/2 sash under shallow segmental lava-rock heads; invented eave brackets removed; north remainder of the outline demoted to a low plain block. Dark basaltic stone and hipped roof retained; lost cupola not modelled.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: North remainder demoted to a low foundation plinth (no second-building block); hipped roof lowered/lengthened (ridge 9.6->9.0 m, longer ridge, wider overhang); windows narrowed to narrow 2/2 sash with meeting rail under segmental heads. Regression: modest 3x4-bay hall, inset doorway + flush upper door, lost cupola absent.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
