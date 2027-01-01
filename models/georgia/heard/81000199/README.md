---
nrhp_ref: '81000199'
name: Heard County Jail
state: georgia
county: heard
city: Franklin
address: Court Sq. and Shady Lane
gers_id: b42d944c-412b-4a98-b392-90bd36d45b29
overture_version: 2
status: finished
held_reason: null
lon: -85.0992165
lat: 33.280327
eave_height_m: 6.8
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000199
sculpt: sculpt.py
anchor:
  lon: -85.0992165
  lat: 33.280327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000037c5e3a25a4655c0a5f5b704e0a3404068976f7d584655c0a5f5b704e0a3404068976f7d584655c0eb39e97de3a3404037c5e3a25a4655c0eb39e97de3a3404037c5e3a25a4655c0a5f5b704e0a34040
  bbox:
  - -85.099282
  - 33.280274
  - -85.099151
  - 33.28038
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000199 — Heard County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge. Stage-3 judge (JUDGE.md): 3.60 PASS, largest discrepancy: side/rear barred-window rhythm and corbelled cornice simplified, chimneys oversized.

## Evidence

1880 Heard County Jail, Franklin: two-story red-brick (American bond) Romanesque-vernacular combined jail/sheriff residence, square form, high pyramidal tower over front centre, hipped main roof in Photos 1-2, corbelled cornice, one-story front porch on four square wooden columns, central front door with transom flanked by one-over-one windows, second-floor central arched opening flanked by four-over-four barred windows, pair of small arched tower openings above, three interior brick chimneys, 1960s framed shed additions east/west and 1930s rear shed. Front faces south (Photo 1: front+east, facing NW).

## Match decision

Chosen score 34.2 (>=34), dist 5.8 m, area 142.8 m2, margin 14.1 over 284.9 m2 neighbour to south; 12.2x11.7 m square fits square-plan text. Identity confidence moderate-high; porch/sheds lie outside footprint.
Chosen GERS `b42d944c-412b-4a98-b392-90bd36d45b29` v2, score 34.2, dist 5.8 m,
area 142.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-85.09921650, 33.28032700), never the NRHP point
(-85.09912610899994, 33.28022623700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): stepped two-offset corbelled cornice, chimneys shrunk (0.8→0.55 m, top 10.2→9.7 m), vertical bars added to side/rear/front upper barred windows; no other geometry changed.
   Regression check vs stage-3: change is targeted at the discrepancy only; window/bay regularity preserved, no complexity without evidence.

Eave 6.8 m / tower total 13.5 m from two-story form + photo proportion; Overture height 4.77 m not used (below two-story eave).
Gaps/inference: Porch and shed additions modelled beyond footprint as documented; roof material/colour inferred dark from B/W photos; side/rear window counts from Photos 1-3 rhythm.

## Judge reviews

# Judge review - 81000199 (Georgia j-ga1, independent judge, local only)

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: side/rear barred-window rhythm and corbelled cornice are simplified and chimneys read oversized against Photos 1-2
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Two-story square red-brick mass, central front pyramidal tower, hipped main roof, one-story porch on square columns and east/west shed additions all read correctly against Section 7 and Photos 1-2. Front door/transom flanked by windows, upper central arched opening and paired small tower arches are present, though tower arches are small in render and side windows are a regularised rhythm rather than a surveyed count. Brick palette in code is correct (render lighting washes it pale); dark roof is inferred from B/W photos, flagged in README. Footprint 12.2x11.7 m square, score 34.2, fits square-plan text; porch/sheds beyond footprint are documented additions.
Regression/detail check: windows regular, no irregular overlap; tower cap is a pyramidal roof not a spire/statue, chimneys (three) and porch columns present, no signage invented. No complexity without evidence.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: side-elevation barred-window rhythm still reads sparse against Photo 1 and the red brick washes pale in render, though the stage-5 corbelled cornice, window bars and smaller chimneys landed
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Re-read Section 7, viewed cache-ga1 photos and fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. Square two-story mass, front pyramidal tower, hipped roof, four-column porch and shed additions match text/photos; front door/transom, central arched opening and paired tower arches are present. Brick palette is correct in code. Footprint square fits square-plan text.
Regression/detail check: no regression vs stage-3; windows regular with added bars, tower cap pyramidal (not spire/statue), three chimneys now proportionate, no signage invented. Sculpt.py not edited.
