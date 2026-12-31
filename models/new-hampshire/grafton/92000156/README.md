---
nrhp_ref: 92000156
name: Carr, Daniel, House
state: new-hampshire
county: grafton
city: Haverhill
address: Brier Hill Rd. N side, 1.5 mi. from jct. with NH 10
gers_id: 306f4025-d33a-46c7-9874-b4ceb0e2aacd
overture_version: 4
status: finished
lon: -72.00272136666666
lat: 44.10920095
eave_height_m: 6.1
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000156
sculpt: sculpt.py
anchor:
  lon: -72.00272136666666
  lat: 44.10920095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f541e0922d0052c0035a5fc9fa0d4640126ff8382e0052c0c97b3084f70d4640900cdefc2b0052c094b0259af60d4640792c6cbc2a0052c096cb46e7fc0d46409051f9322c0052c0fbbec980fd0d46408a0453cd2c0052c09ec20078fa0d4640f541e0922d0052c0035a5fc9fa0d4640
  bbox:
  - -72.0028212
  - 44.1090882
  - -72.0026084
  - 44.1092988
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 5.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b5b585b5-04b2-4c04-8803-db805926b8d6
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000156 — Carr, Daniel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos 1–2 viewed)

Ca.1820 2-1/2-story five-bay-by-two-bay one-room-deep main house facing south,
butt-end clapboards, wood-shingle pedimented gable roof, stone foundation,
central entrance with pilaster surround/five-light transom/two granite steps,
12/12 sash with louvered blinds, 12/8 attic gable sash, second-floor windows
framed into eave. North: 1-1/2-story three-bay ell (brick chimney mid-ridge,
east porch, west screen porch flush with main, west gabled dormer, north gable
sash), 1-1/2-story west wing (south two 8/12 windows, west door + arched gable
window), breezeway/shed to barn/garage east. Photo 1 looking N at S+E
elevations; Photo 2 looking SE at W+N elevations. Text+photos; Mapillary not used.

## Match decision

Confident. Chosen GERS `306f4025-d33a-46c7-9874-b4ceb0e2aacd` v4, score 90.0,
dist 0.0 m point-in-footprint, area 210.4 m², Microsoft ML Buildings; margin
over next candidate (19.6). Rejected 0664625c (359.2 m², 20.4 m east) as the
separate barn/garage complex — breezeway/barn not modelled. Chosen outline is
the merged main+ell+wing/porch L (11.41 × 22.12 m frame, NW notch); ML
partition of west wing vs screen porch is simplified in the outline, flagged.
Anchor = footprint ring vertex-mean (-72.00272136666666, 44.10920095), never
the NRHP point (-72.002704519, 44.109138585).

## Model / stages / palette / heights

1. Massing: main block u -5.12..6.29 × v -11.20..-2.90 (ANG -15.8°, front
   south at v=-11.20), ell east strip to v=6.60, north shed strip to v=10.92,
   west wing/porch block; gable roofs per section.
2. Openings/features: five-bay front with center door, side 2-per-floor +
   attic gable sash, ell porch/west windows + dormer, wing door/arched window.
3. Refinement: stone foundation band, dark louvered blinds, pilaster entrance
   surround + transom + granite steps, ell brick chimney, east porch roof/posts.

Palette: white clapboard, grey-brown wood shingle, dark-green blinds.
Heights: main eave 6.1 m / total 8.9 m (2-1/2 stories, photo pitch); ell
3.9/6.2 m, wing 3.2/4.8 m, north shed 3.0/4.6 m.

## Judge reviews

# Judge review — 92000156 Carr, Daniel, House
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/5/4/4/4 = 4.2
Verdict: PASS
Largest discrepancy: Minor: breezeway/barn excluded as separate complex; no major discrepancy in modelled house.
footprintProblem: none
2.5-story five-by-two-bay main house, north ell and west wing match photos and merged L outline.
Central entrance, 12/12 sash, attic gable sash, ell dormer and wing arched window are detailed and regular.
Stone foundation, louvered blinds, pilaster surround, transom and granite steps are present.
Point-in-footprint match is confident; separate barn/garage correctly rejected.
