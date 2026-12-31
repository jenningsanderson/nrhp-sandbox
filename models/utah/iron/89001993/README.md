---
nrhp_ref: 89001993
name: US Post Office--Cedar City Main
state: utah
county: iron
city: Cedar City
address: 10 N. Main
gers_id: 452b962a-fe1c-459f-8532-2ec15f5db1cc
overture_version: 3
status: held
lon: -113.06119256666666
lat: 37.67773928333333
eave_height_m: 9.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001993
anchor:
  lon: -113.06119256666666
  lat: 37.67773928333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003abe07f9ea435cc003250516c0d64240823cbb7ceb435cc0f790f0bdbfd64240221d797beb435cc0c071be7dc2d64240e57ff277ef435cc0d8b38c79c2d642408560b076ef435cc0b94379d5b9d642402e6c729deb435cc024b2b4f8b9d64240cf4c309ceb435cc03ba69311bcd64240312592e8e5435cc02308a1cdbbd64240496760e4e5435cc01e407562c5d642405a9b6b3de8435cc0dc7ef964c5d642402acf17d6e8435cc048f36cfbc3d642401d1ec2f8e9435cc0619797b2c2d642403abe07f9ea435cc003250516c0d64240
  bbox:
  - -113.061491
  - 37.6775462
  - -113.0609065
  - 37.677899
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 89001993 — US Post Office--Cedar City Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

US Post Office Cedar City Main, 10 N Main: Neo-Classical Revival 2-story red tapestry brick on raised granite basement, flat tar roof, 7 flat-arched bays symmetrical west facade, 5 central bays recessed fronted by 6 engaged fluted terra-cotta Ionic colossal columns, terra-cotta entablature/dentil cornice/belt course, solid brick parapet with terra-cotta coping, granite steps/landing/buttresses with cast-iron lanterns, molded terra-cotta entry, 1/1 double-hung first floor, square 2-light second floor, end wings pedimented frontispieces, side facades 5 bays, rear U-shaped 2nd floor + loading platform. Text Section 7 + Photos pp.1-6 viewed.

## Match decision

Top candidate 452b962a named 'Cedar City Offices' (2.0 m, score 38.0, 1400 m2 merged): west 21x29 m block is post office (west facade, 7 bays), east merged annex not modelled. Name/address convergence; identity held (merged).
Anchor = footprint ring vertex-mean (-113.06119256666666, 37.67773928333333),
never the NRHP point [-113.06150903399998, 37.677593466000076]. Footprint 1399.5 m2, dist 2.0 m,
score 38.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Cedar City Offices'.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 9.4 m, total 10.6 m. Parapet eave 9.4/total 10.6 m from photos (2 story + raised basement); Overture height 9.1 m supports.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Excluded east merged annex volume - only west post-office block modelled; recessed 5 central bays behind 6 enlarged engaged Ionic columns with bases/capitals, terra-cotta entablature/belt course/dentil brackets, pedimented end wings, granite steps/buttresses/lanterns, parapet coping, 7-bay west and 5-bay side rhythms with flat-arch lintels; dark glass, panelised walls. Merged-footprint identity remains held.

## Judge reviews

# Judge review — 89001993 US Post Office--Cedar City Main (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 1/5
- Features: 1/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/1/1/3/2 = 2.00
Verdict: HELD
Largest discrepancy: Neo-Classical identity absent in render: 7-bay west facade, 6 engaged fluted Ionic columns, terra-cotta entablature/dentil cornice, granite steps/buttresses/lanterns do not read, and a spurious annex volume is modelled from the 1,400 m2 merged outline.
footprintProblem: merged

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Exclude east merged annex; model only the west 21x29 m post-office block.
2. Build recessed 5 central bays with 6 colossal Ionic columns, pedimented end wings, terra-cotta coping/belt course.
3. Add 1/1 first-floor and square 2-light second-floor sash in 7+5 bay rhythm, raised granite basement, steps and lanterns.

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

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: East annex excluded, but 6 engaged Ionic columns/recessed 5 bays/terra-cotta entablature not legible in render viewpoint; merged 1,400 m2 outline/anchor held.
footprintProblem: merged
Regression check: Improvement, no regression vs stage-3: spurious annex volume removed, 7+5 bay rhythm regular; colonnade detail viewpoint-hidden/token.
