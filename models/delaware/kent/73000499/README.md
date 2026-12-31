---
nrhp_ref: '73000499'
name: Old Stone Tavern
state: delaware
county: kent
city: Little Creek
address: Main St.
gers_id: 8ba4d7fe-d918-4c26-a94b-e723bf013467
overture_version: 2
status: held
lon: -75.44693955
lat: 39.164055075
eave_height_m: 6.0
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000499
anchor:
  lon: -75.44693955
  lat: 39.164055075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000005dac29899dc52c060843af6fd94434046c6b4809adc52c0a0a9d72d02954340f86aecb79bdc52c094b99e8d01954340b77efacf9adc52c0c0d42a55fd94434005dac29899dc52c060843af6fd944340
  bbox:
  - -75.4470043
  - 39.1639811
  - -75.4468748
  - 39.164129
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: dc646ed3-9b69-47b7-a141-8d1540b626dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000499 — Old Stone Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1,5 (west front),3 (rear frame wing). 'five-bay, one-room-deep, two-story Georgian building constructed of dressed stone. At the eave line, a corbelled cornice of rubbed brick... distinguishes the west, or front, facade. The roof is pierced by three dormers... A portico of recent date covers the first story of the three center bays... On the east facade is a two-story frame wing... south facade is an unbroken stone wall'. Photos: stone walls, three gabled dormers, flat portico on columns, end chimneys.

## Match decision

Top candidate accepted: exact Overture name 'Old Stone Tavern', score 67.8, dist 22.2 m, 101.6 m2 rectangle 15.0x6.8 m = stone main block only. East two-story frame wing and its porch are NOT in the footprint and are not modelled (footprint problem: wing excluded). Identity confident by name + one-room-deep proportions.
Chosen GERS 8ba4d7fe-d918-4c26-a94b-e723bf013467 v2, score 67.8, dist 22.2 m,
area 101.6 m2, Overture height 3.041351556777954, name 'Old Stone Tavern',
evidence ['dist 22.2m', "name-sim 1.00 'Old Stone Tavern'", 'road-name in building name']. NRHP point [-75.44715235699994, 39.16427365700008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.44693955, 39.164055075), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 6.0 m, total 9.9 m. Eave 6.0 m, ridge 8.9 m, chimneys 9.9 m (2 stories+finished attic with dormers, Photos pp.1,5). Overture height 3.04 m not used.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

Stage 5 (fix, HELD 3.2): added documented two-story shiplap frame wing on east facade (Sec.7 + photo p.3; trim material vs stone main block, gable roof axis east, eave 5.4 m/ridge 7.4 m) with porch along its south facade turning the corner onto the main block's east facade (shed roofs, columns, floor slabs); removed invented regular five-bay east rear facade — east wall now only north-of-wing window column + door under porch wrap. Wing is outside the Overture footprint (footprintProblem too-small stands); its size/position (u -0.5..4.0, v 3.4..9.4) are estimated from photo p.3, no dimensions in text — inferred, labelled in sculpt.py. Render checked: wing + wrapping porch read clearly against stone block. Regression: front five-bay regularity untouched.

## Judge reviews

Final scores: 3.0/3.5/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: The documented two-story east frame wing and its porch are omitted, with an invented five-bay rear facade modelled in their place.
footprintProblem: too-small

Independent critical judge (KJ3), did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render and sculpt.py against nomination Text Sec. 7 and Photos pp. 1 and 3 (cache-K3).

Justification: The five-bay, one-room-deep, two-story dressed-stone main block is recognizable: steep gable roof, three front dormers, end chimneys, flat portico over the three center bays on columns, and stone/grey-shingle palette all match photo p. 1, and the south wall below the attic pair is correctly blank. But the building as documented is not only this block: Sec. 7 and photo p. 3 show a two-story shiplap frame wing on the east facade with a porch wrapping toward the main block, none of which is modelled, while the east wall instead gets a regular invented door-and-windows rhythm. The corbelled rubbed-brick cornice is only a cream trim band, and chimney caps/positions are crude. Fenestration regularity on the front is good; the rear regularity is fabricated.

Identity: Confident for the main block by exact Overture name 'Old Stone Tavern' and 15.0 x 6.8 m one-room-deep proportions, but the footprint covers only the stone block, so it is too-small for the documented building complex.

## Re-judge stage 5 (KR5, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: East frame wing and wrapping porch are now present but their size/placement are estimated and extend beyond the too-small Overture footprint, with flat trim instead of shiplap weatherboard.
footprintProblem: too-small

Justification: Stage-5 fix verified in candidate (=stage-5.gltf) render, sculpt.py, Text Sec.7 and photos pp.1/3: two-storey east wing with gable roof and porch along its south face turning onto the main block's east facade added; invented regular five-bay east rear removed (only north-of-wing window column, upper pair, door under porch wrap). Front five-bay stone block, three dormers, end chimneys, flat portico and blank south wall below attic pair unchanged — no regression. Held below pass because wing dimensions/position have no textual source (inferred from photo p.3), wing material is plain trim with no shiplap texture, porch shed roofs render fragmented, and corbelled rubbed-brick cornice remains a cream band. Identity confident for main block by exact Overture name 'Old Stone Tavern' and 15.0x6.8 m one-room-deep proportions; footprint covers stone block only.
