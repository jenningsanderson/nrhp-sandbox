---
nrhp_ref: '66000312'
name: Cataldo Mission
state: idaho
county: kootenai
city: Cataldo
address: Off U.S. 10
gers_id: 03d6a7d7-8e72-4718-896d-b0e5a0609f54
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.3582535
lat: 47.548609275
eave_height_m: 7.6
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000312
sculpt: sculpt.py
anchor:
  lon: -116.3582535
  lat: 47.548609275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab459feaeb165dc0407ad4a93cc647406273c410ef165dc0223317b83cc647400ed18d55ef165dc086877a0b35c6474058a3682fec165dc09d9b36e334c64740ab459feaeb165dc0407ad4a93cc64740
  bbox:
  - -116.3583578
  - 47.548489
  - -116.3581492
  - 47.548728
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000312 — Cataldo Mission

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

rectangular gable-roofed church 91ft10 long incl porch x 40ft8 wide x 52ft2 high, front north Greek Revival portico modified Tuscan six columns, triglyph cornice, modified Baroque pediment four wooden urns + cross, sunburst around bulls-eye window, deep-set windows thick walls east/south/west, clapboard painted yellow white trim, rock foundation. Photos front north/northwest/rear.

## Match decision

named Cataldo Mission, polygon overlap, outline 26.4x15.7m vs documented 28.0x12.4m, model at documented width inset.
Anchor = footprint ring vertex-mean (-116.358253500, 47.548609275), never the NRHP point
(-116.35762060804961, 47.5493292352251). Overture 2026-12-16.0, GERS 03d6a7d7-8e72-4718-896d-b0e5a0609f54 v2,
score 55.0, dist 77.6m, area 376.8m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.6 m / total 15.9 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.8, 0.63, 0.29, 1], roof [0.46, 0.39, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: side window count from photos approximate; urns simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Baroque pediment rebuilt as stepped/curved profile seated on cornice (not triangular); four urns seated ON pediment steps with pedestal/body/lid (no float); sunburst of 16 trim rays around bulls-eye disc in pediment face; triglyphs above six columns; ridge raised 13.6->14.9m and cross top at 15.9m = documented 52ft2.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 3/3.5/2.5/4/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Urns float detached beside a triangular pediment; 13.6m vs documented 52ft2 (15.9m), no sunburst
footprintProblem: none
Final scores: 3.5/3/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Side windows sparse and deep-set thick-wall reveal not read; pediment/urns/sunburst now seated at documented height
footprintProblem: none
