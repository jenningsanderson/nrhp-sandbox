---
nrhp_ref: 95001067
name: Kanab Library
state: utah
county: kane
city: Kanab
address: 600 South 100 E.
gers_id: 00454624-e447-4e70-86b8-ca992ac1fbde
overture_version: 2
status: held
lon: -112.52151266666665
lat: 37.04860016666667
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001067
anchor:
  lon: -112.52151266666665
  lat: 37.04860016666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b7ed7bd45f215cc042e8a04b38864240bdc458a65f215cc083a3e4d539864240ebe0606f62215cc0dcba9ba73a864240f77475c762215cc09c33a2b437864240b80721205f215cc091b932a836864240a69c2ff65e215cc0c009850838864240b7ed7bd45f215cc042e8a04b38864240
  bbox:
  - -112.521654
  - 37.048543
  - -112.521421
  - 37.048665
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
---

# 95001067 — Kanab Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Kanab Library 1930s public works: 1-story rectangular brick Prairie School/Art Deco, entrance north elevation, west elevation to 100 East, symmetrical design, abstract geometric stick-work at corners/above entrance/below roof edge, double fixed-light doors flanked by double-hung windows, rock-faced stone foundation/stairways, deep brown brick, cream plaster panels between windows, flat roof, white stick-work, aluminum porch covers over main/basement stairs. Text Section 7 + Photos pp.1-6 viewed.

## Match decision

Nearest candidate 00454624 (8.5 m, score 31.5, 178 m2, 20.7x13.5 m) east of point; rectangular block size/orientation converge, margin over NW candidate. Nearest <=25 m rule.
Anchor = footprint ring vertex-mean (-112.52151266666665, 37.04860016666667),
never the NRHP point [-112.52171404399996, 37.048656236000056]. Footprint 177.6 m2, dist 8.5 m,
score 31.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 6.0 m. Parapet eave 5.2/total 6.0 m from photos (1 story + raised basement); Overture height 4.1 m low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Projecting symmetrical north entrance with double doors, white geometric stick-work (trim) at entrance/corners/roof edge, cream plaster panels between regular windows on all elevations, raised-basement windows, rock-faced stair cheeks and south basement stair with aluminium porch cover; dark glass replaces white window infill; panelised walls. Long footprint retained as matched (20.7x13.5 m) with entrance projection breaking the box read.

## Judge reviews

# Judge review — 95001067 Kanab Library (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 1/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/1/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Prairie School/Art Deco identity missing: north entrance, geometric stick-work, cream plaster panels, rock-faced foundation/stairways and porch covers are absent; windows are sparse and irregular on a long low box.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Build symmetrical north entrance with double fixed-light doors flanked by double-hung windows and white stick-work at corners/entrance/roof edge.
2. Add cream panels between regular windows, raised basement, stone stairways and aluminum porch covers.
3. Check 20.7x13.5 m footprint against the 1-story rectangular plan; model reads too long/low.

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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Prairie/Art Deco stick-work and cream panels present but token; long low 20.7x13.5 m box still dominates symmetrical north entrance.
footprintProblem: none
Regression check: No regression vs stage-3: flat roof retained (pyramid read is flat-box triangulation in PNG renderer), regular windows/basement sash added.
