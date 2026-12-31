---
nrhp_ref: '87001588'
name: Oneida County Courthouse
state: idaho
county: oneida
city: Malad
address: Court St.
gers_id: cf7b48e8-c620-45dc-b4bd-d7dabd09766b
overture_version: 2
status: finished
held_reason: null
lon: -112.243865
lat: 42.1864515
eave_height_m: 9.5
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001588
sculpt: sculpt.py
anchor:
  lon: -112.243865
  lat: 42.1864515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029266f80990f5cc0a8c5e061da17454058aa0b78990f5cc0ce88d2dee0174540a4ab74779d0f5cc09f0436e7e01745407427d87f9d0f5cc07841446ada17454029266f80990f5cc0a8c5e061da174540
  bbox:
  - -112.243988
  - 42.186352
  - -112.243742
  - 42.186551
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001588 — Oneida County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; front orientation flagged; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1939 WPA Art Deco Oneida County Courthouse, detached rectangular two-story on raised basement, front five bays with centered outset entry bay and flanking bays successively set back, two sets of double doors with vestibule, etched transom 'Oneida County' (lettering not modelled), steel/concrete frame veneered pressed brick common bond mottled yellow to burnt orange, soldier rows above windows/below cornice, header sills, concrete watercourse, flat roof, cream terra cotta foliate/sheaf/zigzag on fluted entrance pillars, entry surround, cornice string courses and planters, successively set-back geometric/foliate terra cotta pillars. Photo 1 viewed: tall terra-cotta entry tower center, brick wings, banded parapet.

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 440.5 m2, 20.3x22.0 m; margin over next candidate (3.4). Front taken as east face toward Court St. (same frontage as Presbyterian church east entry south of it); flagged for judge.
Chosen GERS `cf7b48e8-c620-45dc-b4bd-d7dabd09766b` v2, corrected score 90.0, dist 0.0 m,
area 440.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-112.243865, 42.1864515), never the NRHP point
(-112.24374228499994, 42.18653490300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.5 m / total 10.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Terra cotta ornament/etching simplified to trim bands/pillars; side/rear openings follow rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.
