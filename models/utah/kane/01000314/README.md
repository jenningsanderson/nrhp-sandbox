---
nrhp_ref: 262348
name: Stewart--Woolley House
state: utah
county: kane
city: Kanab
address: 106 W 100 N
gers_id: 6c39e3d0-d228-4cc9-89bb-4b26022ae982
overture_version: 2
status: held
lon: -112.5310545
lat: 37.05015066666667
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000314
anchor:
  lon: -112.5310545
  lat: 37.05015066666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000073f7100fd215cc0e6400fb56d8642401f813ffcfc215cc0103cbebd6b864240a81c93c5fd215cc040c05ab56b864240a81c93c5fd215cc01e520c9068864240f030ed9bfb215cc0eecd6f9868864240c1ac50a4fb215cc0e6400fb56d864240073f7100fd215cc0e6400fb56d864240
  bbox:
  - -112.531114
  - 37.050066
  - -112.530982
  - 37.050223
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 01000314 — Stewart--Woolley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Stewart-Woolley House 1872/enlarged 1889-1900, 106 W 100 N, Kanab: 1.5-story brick cross-wing, sandstone foundation, asphalt shingle roof, Gothic/Victorian details, gable dormers, hip knobs, balcony balustrades, bracketed gables over east entrance and two small balconies, box bay, square Tuscan porch columns, 2 corbelled brick chimneys, south porch original/north porch new, painted white, black shutters, double-hung windows. Text Section 7 + Photos pp.1-10 viewed.

## Match decision

Point-in-footprint top candidate 6c39e3d0 (score 90, 173 m2), L-shaped cross-wing outline matching south+west oldest wings and north wing; margin large.
Anchor = footprint ring vertex-mean (-112.5310545, 37.05015066666667),
never the NRHP point [-112.53107578999999, 37.050068088000046]. Footprint 173.1 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.8 m. Eave 4.2/ridge 6.6 m, hip knobs 6.8, from photo proportion (1.5 story); Overture height 4.5 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Seated hip knobs on ridge ends (removed floating corner cones), black shutters on the regular east/south double-hung rhythm, box-bay windows/bands on three faces, bracketed east-entrance gable on square Tuscan columns, north (new) porch with balcony balustrade and south (original) porch deck/rail/entablature, gable windows; panelised walls/roof panels and dark glass so openings read. Regression/detail: windows kept regular, no floating geometry.

## Judge reviews

# Judge review — 01000314 Stewart--Woolley House (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 4/5
- Footprint fit: 4/5

Final scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Openings/features: black-shutter double-hung rhythm, box bay and balconies barely read, and the hip knobs float detached from the roof in the render.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Seat hip knobs on the hips and remove floating geometry.
2. Add regular shuttered double-hung windows on all documented elevations, the box bay, bracketed east-entrance gable and both balcony balustrades with square Tuscan porch columns.
3. Verify south (original) vs north (new) porch extents against Photos pp.1-10.

## Re-judge — stage 5 (independent, 2026-12-30)

Independent re-judge (did not sculpt/fix/judge this model originally).
Rendered `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
and `rounds/stage-3.gltf` with `pipeline/render_gltf_png.py`; compared
against cache-ut2 nomination Photos/Section 7 evidence, README
(incl. Stage 5 notes) and prior JUDGE.md above. Wall texture/colour
judged from embedded texture + sculpt palette (PNG renderer does not
draw wall texture and triangulates panels); massing/openings/features
from render. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Cross-wing massing and shuttered rhythm now read, but balconies/box bay remain token and roof intersections are messy against Photos pp.1-10; below pass mean.
footprintProblem: none
Regression check: No regression vs stage-3: floating hip knobs removed, windows regular, porches/balustrades added; panel triangulation is renderer artifact.
