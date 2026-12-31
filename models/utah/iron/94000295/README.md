---
nrhp_ref: 94000295
name: Meeks--Green Farmstead
state: utah
county: iron
city: Parowan
address: Approximately 40 N. 400 West
gers_id: 0cb52368-4d3f-4459-adc9-20481589b4ef
overture_version: 4
status: held
lon: -112.83626815
lat: 37.84268305
eave_height_m: 2.7
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000295
anchor:
  lon: -112.83626815
  lat: 37.84268305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f79d150786355cc0ffd0274ddeeb42405cc246fe85355cc0c5d853bcdbeb4240e6d99bce84355cc0bfd364c6dbeb424080b56ad784355cc0f9cb3857deeb4240f79d150786355cc0ffd0274ddeeb4240
  bbox:
  - -112.8363054
  - 37.8426433
  - -112.8362309
  - 37.8427228
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 94000295 — Meeks--Green Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Meeks/Green Farmstead, Parowan: c.1851 hewn log cabin 20x16.25 ft, half-dovetail notching, filler strips/little chinking, stone/wood piers, south primary elevation central door flanked by evenly spaced 6/6 double-hung windows, west adobe firebox, later floorless vertical-plank rear lean-to 12x30 ft open west, north door to lean-to. Granary c.1910 north, shed, log barn c.1910 northwest are separate farmstead buildings NOT modelled. Text Section 7 + Photos pp.1-4 viewed.

## Match decision

REASSIGNED: top candidate 72298e2d (534 m2) is merged farmstead/lot outline west; chosen 0cb52368 (14.0 m, score 26.0, 55 m2, 6.5x8.8 m) at southeast matches cabin 20x16.25 ft + rear lean-to depth and SE site position. Identity held (farmstead).
Anchor = footprint ring vertex-mean (-112.83626815, 37.84268305),
never the NRHP point [-112.83642962299996, 37.84263148100007]. Footprint 55.1 m2, dist 14.0 m,
score 26.0, sources ['Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: board wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 2.7 m, total 4.6 m. Eave 2.7/ridge 4.6 m from photos (1-story log cabin on piers); Overture height 1.3 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Cabin raised on stone/wood piers with floor plate only (slab removed), west adobe firebox at gable end with own stack (roof chimney removed), half-dovetail corner blocks, log courses/filler strips on all cabin walls, lean-to vertical-plank strips with open west panel and north door, south central door flanked by 6/6 sash with surrounds; panelised walls. Farmstead identity remains held pending verification vs granary/barn, GERS unchanged.

## Judge reviews

# Judge review — 94000295 Meeks--Green Farmstead (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Cabin + lean-to mass and log striping read, but cabin sits on a slab (no stone/wood piers), west adobe firebox becomes a roof chimney, half-dovetail notching/filler strips absent, and lean-to roof is an oversized flat plane; farmstead identity held.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Verify chosen 55 m2 SE footprint is the cabin vs merged farmstead outline/granary/barn.
2. Raise cabin on piers, model west adobe firebox at gable end, half-dovetail corners, little chinking.
3. Shrink rear lean-to to 12x30 ft vertical-plank, floorless/open west, with north door; south central door flanked by 6/6 sash.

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
Largest discrepancy: Cabin on piers with log courses/firebox/lean-to now reads, but farmstead identity (cabin vs granary/barn in merged outline) held and half-dovetail/filler detail token.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: slab removed, roof chimney replaced by west firebox, lean-to shrunk/opened; openings regular.
