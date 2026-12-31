---
nrhp_ref: 87002061
name: Mt. Carmel School and Church
state: utah
county: kane
city: Mt. Carmel
address: Off UT 89
gers_id: d56d21bf-0dd0-4849-812d-d7dc461f7c31
overture_version: 1
status: held
lon: -112.6661886625
lat: 37.246654625000005
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002061
anchor:
  lon: -112.6661886625
  lat: 37.246654625000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000072eab93ba12a5cc01530cbe8919f424060066344a22a5cc0afee586c939f4240f5dfde90a12a5cc0ccd3b9a2949f424065677682a22a5cc090e3e203969f4240a67b421ba52a5cc0e521f884919f42405352712da42a5cc09e8fd728909f42405971056fa32a5cc0b06a5a73919f424018570163a22a5cc0992ec4ea8f9f424072eab93ba12a5cc01530cbe8919f4240
  bbox:
  - -112.6663273
  - 37.2465795
  - -112.6660909
  - 37.2467656
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
---

# 87002061 — Mt. Carmel School and Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Mt Carmel School and Church: 1-story T-shaped limestone building, hip roof, crowning bell tower; stem c.1890 random ashlar, rebuilt 1923-24 with rear crosswing random rubble, hip roof over both, concrete sills/lintels, symmetrical openings, door in each of three ends, 6/6 double-hung sash side walls. Text Section 7 + Photos pp.1-4 (east facade, southwest corner) viewed.

## Match decision

Point-in-footprint top candidate d56d21bf named 'Old Rock Church' (score 90, 212 m2), T outline rotated c.45deg matching stem+crosswing; name convergence.
Anchor = footprint ring vertex-mean (-112.6661886625, 37.246654625000005),
never the NRHP point [-112.66616614099996, 37.24663090900003]. Footprint 211.5 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap'],
name 'Old Rock Church'.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.6 m. Eave 4.4/hip ridge 6.4, bell tower total 8.6 m from photos (1 story stone + tower); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Rebuilt crowning bell tower larger/taller with arched openings on four sides, pyramid cap and finial; T-plan stem/crosswing legibility with regular 6/6 sash on all long sides, concrete lintels, doors/steps in three ends, rubble coursing bands on crosswing vs smoother ashlar stem, corner quoins; dark glass, stone trim; panelised walls.

## Judge reviews

# Judge review — 87002061 Mt. Carmel School and Church (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 1/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 2/1/2/3/4 = 2.40
Verdict: HELD
Largest discrepancy: Bell tower is a tiny token on an over-wide blank hip roof; T-plan stem/crosswing, symmetrical 6/6 side windows and doors in three ends do not read.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Rebuild T-plan proportions (stem vs rear crosswing) within the named 'Old Rock Church' footprint and raise crowning bell tower to documented prominence.
2. Add regular 6/6 double-hung sash on side walls, concrete sills/lintels, door in each of three ends.
3. Differentiate random ashlar stem from random rubble crosswing.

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

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: T-plan and regular 6/6 sash now read, but bell tower enlarged beyond the small crowning cupola in Photos pp.1-4 and hip roofs remain over-wide/flat.
footprintProblem: none
Regression check: Detail overshoot vs stage-3/photo on bell-tower scale; otherwise no regression: doors in three ends, ashlar/rubble differentiation added.
