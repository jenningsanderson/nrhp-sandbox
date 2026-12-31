---
nrhp_ref: 82003214
name: Mineral County Courthouse
state: nevada
county: mineral
city: Hawthorne
address: 551 C St.
gers_id: cbef819f-42b3-45c3-92ab-d21dc2a5cc31
overture_version: 2
status: finished
held_reason: null
lon: -118.626972725
lat: 38.525240575
eave_height_m: 8.1
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003214
anchor:
  lon: -118.626972725
  lat: 38.525240575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074df20101ea85dc0feccc5843d434340595d989622a85dc0ec8fe67e3d434340657e7f9422a85dc00dbb39a638434340b5a09c0d1ea85dc08a3842ab3843434074df20101ea85dc0feccc5843d434340
  bbox:
  - -118.6271111
  - 38.5251663
  - -118.6268343
  - 38.5253149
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
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003214 — Mineral County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Mineral County Courthouse (1883, ex-Esmeralda Co.), 551 C St, Hawthorne.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Two-story rectangular
unreinforced brick building, one-story portico, complex roofline, park-like
setting; symmetrical painted brick walls, belt course, slightly arched brick
window/door openings, 2/2 double-hung wood windows, low-pitched intersecting
gables forming pediments on each facade, several interior brick chimneys,
original bell tower removed, wood-shingle roof, brick gable ends, boxed
cornice with double brackets; surviving east portico concrete (1930s),
central one-bay five-sided portico, six columns, large five-sided stair run;
south two-story vault addition (1930s) replaced side portico; central E-W hall.
MATCH FLAG (reassigned by name): NRHP point falls in a16e3384 'El Capitan'
(2,463.6 m2, score 90) — wrong building; chosen cbef819f 'Mineral County
Courthouse' (395.5 m2, 24.1x16.3 m, 255.4 m W, name-sim 1.00).
Frame u=east (front/portico +u end), v=north.

## Match decision

Reassigned by name/address: rejected point-in-footprint a16e3384 'El Capitan' (2,463.6 m2, score 90.0) as wrong building/casino; chosen cbef819f 'Mineral County Courthouse' (395.5 m2, 255.4 m, name-sim 1.00, score 25.0). NRHP point offset — anchor from chosen footprint ring. Anchor = footprint ring vertex-mean (-118.626972725, 38.525240575),
never the NRHP point. Footprint 395.5 m2, dist 255.4 m,
score 25.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.1 m, total 10.4 m. Eave 8.1/pediment ridge 10.4 m two-story courthouse from Photos 1-3; Overture height 6.09 m on chosen footprint rejected vs photo proportion.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: 1930s two-story south vault addition added as blank-ish mass inside the rectangle trace (main block read as north portion), portico and stair rebuilt five-sided (prism entablature/floor, six columns, stacked five-sided treads, angled balcony rails), pediment gables painted-brick faced with lighter shingle roof and trimmed overhang. Windows widened/shortened to 2/2 proportion, three brick chimneys raised clear of roof (total now 11.6 m), double bracket rows. Regression check vs stage 3 (render): belt course, arched openings and east portico retained; window bays regular.

## Judge reviews

# Judge review — 82003214 Mineral County Courthouse

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: two-story painted-brick rectangle, belt course, slightly arched 2/2 windows, pediments each facade, boxed bracketed cornice, several chimneys, six-column east portico. Render has belt/cornice, arched openings, six columns and stairs, but windows too tall/narrow, chimneys sunk, brackets token, south addition absent. Named footprint reassignment away from El Capitan is correct (395.5 m2).

Scores (massing/openings/features/materials/footprint, 0-5):
massing 3, openings 3, features 3, materials 3, footprint 4.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Complex intersecting-gable/pediment roof is a heavy dark mass with pediments not brick-faced, and the 1930s two-story south vault addition is missing; portico is rectangular, not central five-sided with five-sided stair.
footprintProblem: none

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Add south vault addition mass, make portico/stair five-sided, brick-face pediment gable ends, raise chimneys clear of roof, widen/shorten windows to 2/2 proportion, add double brackets.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 (painted brick, belt
course, slightly arched 2/2 windows, pediments each facade, boxed
double-bracket cornice, several chimneys, central five-sided
six-column east portico with five-sided stair, 1930s two-story south
vault addition) + Photos 1-3 in tranche cache, README match record,
depth-buffer renders of candidate vs stage-3. Fix verified: south
vault addition added, portico/stair rebuilt five-sided with six
columns and stacked treads, pediment gables brick-faced with trimmed
overhang, three chimneys raised clear of the roof, double bracket
rows added, windows widened/shortened. Regression check vs stage 3:
belt course, arched bay rhythm and east portico retained, no
irregular openings introduced. Remaining: intersecting-gable roof is
still a heavy dark mass, windows still tall/narrow and dark for 2/2
sash, and the south addition reads lower/shed-roofed with windows
where Photo 3 shows a near-full-height blank vault wall.
Re-Judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: South vault addition is lower and windowed vs the near-full-height blank addition in Photo 3, and the complex pediment roof remains heavy with tall narrow window proportions.
footprintProblem: none
