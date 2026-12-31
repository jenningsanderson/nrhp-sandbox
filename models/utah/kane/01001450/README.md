---
nrhp_ref: 262952
name: Dixon, Maynard, and Edith Hamlin House and Studio
state: utah
county: kane
city: Mt. Carmel
address: UT 89
gers_id: c8e8f189-5e20-4fc9-aea0-898cc6060a73
overture_version: 1
status: held
lon: -112.661087575
lat: 37.253412600000004
eave_height_m: 3.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001450.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001450.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001450
anchor:
  lon: -112.661087575
  lat: 37.253412600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b43fab274e2a5cc085fe53bb70a04240b40b61904f2a5cc0967db2bd71a04240c545a45c502a5cc06e6699ea6ea0424090d959f44e2a5cc05de73ae86da04240b43fab274e2a5cc085fe53bb70a04240
  bbox:
  - -112.6611549
  - 37.2533541
  - -112.6610202
  - 37.2534711
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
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

# 01001450 — Dixon, Maynard, and Edith Hamlin House and Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Dixon House and Studio complex 1939-c.1948, Mt Carmel: house 1939-40 is 1.5-story log, steeply pitched gable roof, stone foundation, board-and-batten gable ends, entrance in north gable dominated by tall narrow stone chimney and enclosed stone projecting vestibule with flatter gable, saddle-notched chinked logs, rectangular footprint with c.6ft east extension at back, exterior rear stair, multi-pane double-hung windows. Studio/garage/bunkhouse/cool house/outhouse are separate contributing buildings NOT modelled. Text Section 7 + Photos pp.1-12 viewed.

## Match decision

Complex: nearest candidate c8e8f189 (21.1 m, score 18.9, 87 m2, height 6.2) taken as house (steep-gable height convergence); larger NE candidate 112 m2 rejected as studio/other complex building. Matched building only modelled; identity held (complex).
Anchor = footprint ring vertex-mean (-112.661087575, 37.253412600000004),
never the NRHP point [-112.661021286, 37.253643312000065]. Footprint 87.3 m2, dist 21.1 m,
score 18.9, sources ['Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: board wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 7.0 m. Eave 3.4/steep ridge 7.0 m from photos (1.5 story log, full-height vault); Overture height 6.2 m supports ridge scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Horizontal log courses with cream chinking (clapboard texture), saddle-notch corner posts, board-and-batten gable battens seated in the triangles, enlarged projecting stone vestibule with flatter gable and taller/wider stone chimney dominating the gable, regular multi-pane sash, rear stair landing/rail; removed floating eave/gable posts; panelised walls. Complex identity (house vs studio) remains held, GERS unchanged.

## Judge reviews

# Judge review — 01001450 Dixon, Maynard, and Edith Hamlin House and Studio (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 4/2/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Steep-gable mass is right but walls read as board, not saddle-notched chinked log, the tall stone chimney + enclosed stone vestibule do not dominate the north gable, and stray posts float at the eave; complex identity (house vs studio) is held.
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Confirm the 87 m2 footprint is the house, not studio/garage, within the complex.
2. Model horizontal log courses with chinking, board-and-batten gable ends, stone foundation, projecting stone vestibule with flatter gable and tall narrow stone chimney.
3. Remove floating posts; add multi-pane double-hung rhythm and exterior rear stair.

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

Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Complex identity held (house vs studio/garage in 87 m2 footprint); log/chink and stone chimney improved but vestibule still does not dominate north gable as in photos.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: floating eave posts removed, log courses/chinking and regular multi-pane sash added.
