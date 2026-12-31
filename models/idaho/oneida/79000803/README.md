---
nrhp_ref: '79000803'
name: Malad Second Ward Tabernacle
state: idaho
county: oneida
city: Malad City
address: 20 S. 100 W. St.
gers_id: 568e258a-11b9-4a66-a479-b60998ac2a29
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.248852163
lat: 42.185106613
eave_height_m: 9.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000803
sculpt: sculpt.py
anchor:
  lon: -112.248852163
  lat: 42.185106613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004dd30c4ee90f5cc0a8401cdab61745403e271829ef0f5cc0148145d9b6174540a9674128ef0f5cc0b1e72109b117454084e4ae6ff10f5cc01c284b08b1174540ba84436ff10f5cc03177d267ac17454094aa48e0ea0f5cc0c636a968ac1745405e0ab4e0ea0f5cc034ac9800b21745408373a14de90f5cc034ac9800b21745404dd30c4ee90f5cc0a8401cdab6174540
  bbox:
  - -112.2491111
  - 42.1849489
  - -112.2486147
  - 42.1852677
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

# 79000803 — Malad Second Ward Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint includes later wings; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914-15 Malad Second Ward tabernacle/stake house, massive red brick, one tall story on elevated basement, double-pitched end-gabled roof, rectangular plan elaborated on street (east, per photo caption 'view from east') side by outset parapeted square corner tower containing main entrance (NE corner in footprint) and parapeted gable with white stone trim and molded belt course following gable angle, large tripartite round-headed green stained-glass window with stepped voussoir/keystone white stone trim, blind arches and fanlights with same motif, gabled overdoors on volute brackets, battlemented tower with shallow buttresses, crosses in gable/tower blind arch (modelled as trim slabs, no lettering). Photo 1 viewed.

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 1067.9 m2; footprint is main block plus NE tower/entry wing and SW rear wing (later LDS complex additions within same Overture outline, modelled lower/plain and flagged). Margin over next candidate (0.0).
Chosen GERS `568e258a-11b9-4a66-a479-b60998ac2a29` v1, corrected score 90.0, dist 0.0 m,
area 1067.9 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-112.248852163, 42.185106613), never the NRHP point
(-112.24880079799999, 42.18512902600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.0 m / total 14.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Stained glass colour, crosses and volute brackets simplified; SW rear wing plain; side/rear openings follow rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: historic tabernacle rebuilt at its own scale inset in the merged LDS-complex outline -- steep east gable (eave 8.2 m, ridge 15.4 m) instead of the shallow 35 m-deep block, narrow battlemented NE corner tower (6.2 m wide, to 15.6 m) with buttresses, blind arch/cross, gabled overdoor and steps inside the outline; SW and NE later additions demoted to low plain blocks with sparse openings. Tripartite round-headed window (documented round heads retained), gable belt course following the roof angle, side windows irregular. Merged-footprint flag stands.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: Merged-outline additions demoted further: NE addition reduced to a low terrace plinth clear of the enlarged tripartite round-headed window, SW addition lowered/shrunk/set back from the south wall; tower top rebuilt as solid parapet band + merlons over a filled flat roof (no hollow parapet box); gabled overdoor rebuilt as pediment on volute brackets; entry stair widened with cheek walls. Regression: steep east gable, battlemented tower, belt course and side windows retained.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
