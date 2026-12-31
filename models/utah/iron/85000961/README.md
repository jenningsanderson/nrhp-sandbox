---
nrhp_ref: 85000961
name: Page, Daniel R. and Sophia G., House
state: utah
county: iron
city: Page Ranch
address: Richie Flat at W. edge of Harmony Mountains
gers_id: 7c6de67d-2ec2-46fc-a8e4-4d8bd2b4859e
overture_version: 1
status: held
lon: -113.42337995
lat: 37.56761195
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000961
anchor:
  lon: -113.42337995
  lat: 37.56761195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000cba7317175b5cc0ec8090d1a6c842407d13f9e4175b5cc07f06e5c7a9c8424010cafb381a5b5cc0b090b932a8c84240a070766b195b5cc01d0b653ca5c842400cba7317175b5cc0ec8090d1a6c84240
  bbox:
  - -113.4234755
  - 37.5675426
  - -113.4232844
  - 37.5676813
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 85000961 — Page, Daniel R. and Sophia G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Page Ranch House 1900: 2-story red brick double cross-wing, central hip section flanked by two gable crosswings forming H, indented front/rear porches (front enclosed, rear frame shed addition), symmetrical facade pairs of double-hung sash each floor in gable ends with arched lintels/raised brick relieving arches, 2 decorative chimneys at crosswing/central intersections, common-bond brick on stone foundation, shutters added, scroll-sawn gable/porch woodwork removed. Text Section 7 + Photos pp.1-4 (SW/NE corners) viewed.

## Match decision

REASSIGNED by name: candidate 7c6de67d named 'Daniel R. and Sophia G. Page House' (name-sim 0.84, 148 m2, 13.8x11 m rotated rectangle) despite 441.7 m from NRHP point (rural point error); exact-name + H-house size convergence. Identity held (distance).
Anchor = footprint ring vertex-mean (-113.42337995, 37.56761195),
never the NRHP point [-113.41929055499998, 37.56770380100005]. Footprint 148.4 m2, dist 441.7 m,
score 21.1, sources ['OpenStreetMap'],
name 'Daniel R. and Sophia G. Page House'.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.2 m. Eave 6.2/ridge 9.2 m from photos (2 story double cross-wing); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Raised central hip roof between crosswings with central sash, arched lintels/relieving arches and shutters on paired south sash, stone foundation band/quoins, enclosed front porch modelled in the H indent, rear frame shed addition differentiated, regular upper side sash, decorative chimney corbel bands; dark glass, panelised walls. Exact-name match 441.7 m from NRHP point remains held pending site/address evidence, GERS unchanged.

## Judge reviews

# Judge review — 85000961 Page, Daniel R. and Sophia G., House (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Best of the tranche (H double cross-wing, paired sash, chimneys, indented porch) but central hip section collapses to a valley, arched lintels/relieving arches and enclosed front porch do not read, and exact-name footprint sits 441.7 m from the NRHP point.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Document rural point error vs exact-name match with address/site evidence before passing footprint fit.
2. Raise central hip roof between crosswings; add arched lintels/raised brick relieving arches, shutters, stone foundation.
3. Model enclosed front porch and rear frame shed addition distinctly; decorative chimneys at crosswing/central intersections.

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

Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Best of tranche (H crosswings, paired arched sash, chimneys, enclosed porch) but exact-name footprint 441.7 m from NRHP point still needs site/address evidence; mean below pass bar.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: central hip raised, arched lintels/shutters/foundation added, windows regular.
