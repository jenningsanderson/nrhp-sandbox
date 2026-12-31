---
nrhp_ref: 786538
name: Kanab Hotel and Cafe
state: utah
county: kane
city: Kanab
address: 19 W. Center St.
gers_id: 12c17521-8cb2-462a-9931-627dad3953cc
overture_version: 1
status: held
lon: -112.52901773333333
lat: 37.04783796666667
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000152
anchor:
  lon: -112.52901773333333
  lat: 37.04783796666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000019671d9fda215cc03f8d7bf31b864240e9e280a7da215cc037ecad3720864240e9e280a7da215cc0ed6fbf3225864240a1134207dd215cc0ed6fbf322586424047f9eefbdc215cc08196ae601b864240ba47db9dda215cc0ab155c621b86424019671d9fda215cc03f8d7bf31b864240
  bbox:
  - -112.5291155
  - 37.0477105
  - -112.5289683
  - 37.0480102
publishable: false
footprint_problem: merged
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

# 03000152 — Kanab Hotel and Cafe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Kanab Hotel and Cafe 1929, 19 W Center: two-part commercial block, 2-story dark red tap brick on concrete, flat built-up roof behind cascading parapet, colossal brick pilasters with concrete caps flanking north facade, storefront plate glass/transom band/wood cornice, western wood awning on posts, sign plate above 2nd-story 1/1 windows, 1-story east concrete-block addition 1958 (angled facade, stucco/rock, vigas) and rear 1-story addition. Text Section 7 + Photos pp.1-12 viewed.

## Match decision

Point-in-footprint top candidate 12c17521 (score 90, 424 m2, 13.1x33.1 m) = original block + rear addition; east addition is separate candidate east, modelled as attached volume within/adjacent to footprint edge. Margin over next large.
Anchor = footprint ring vertex-mean (-112.52901773333333, 37.04783796666667),
never the NRHP point [-112.52900514199996, 37.04775125500004]. Footprint 424.0 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 8.6 m. Two-story parapet eave 7.4/total 8.6 m from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Built north storefront: concrete-capped colossal pilasters, plate-glass/transom band, full wood cornice, awning deck/entablature on posts, stepped cascading parapet and sign plate, regular 2nd-story 1/1 windows; dark-red tap brick with dark glass; 1958 east addition given angled stucco facade, flat roof and vigas, separated from original block; panelised walls.

## Judge reviews

# Judge review — 03000152 Kanab Hotel and Cafe (kane County, Utah)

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
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: North storefront identity is missing in the render: colossal pilasters, plate glass/transom band, wood cornice/awning and sign plate do not read, and the 1958 east addition gets a pitched roof instead of its angled flat/stucco-viga form.
footprintProblem: merged

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Build the north facade: cascading parapet, concrete-capped pilasters, storefront glazing/transoms, awning on posts, sign plate, regular 2nd-story 1/1 windows.
2. Make east addition 1-story angled stucco/rock with vigas; separate it from the point-in-footprint original+rear block.
3. Darken to dark-red tap brick; remove sparse X-like side openings.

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
Largest discrepancy: North storefront (pilasters/plate glass/transom/awning/sign plate) not legible in render viewpoint and east addition merged into outline; dark-red brick correct in palette.
footprintProblem: merged
Regression check: No regression vs stage-3: cascading parapet solid, regular 2nd-story windows, east addition flattened/angled; storefront detail remains viewpoint-hidden.
