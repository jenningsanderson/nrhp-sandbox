---
nrhp_ref: 83004400
name: Ensign-Smith House
state: utah
county: iron
city: Paragonah
address: 96 N. Main St.
gers_id: aaa5dae2-2fc0-4e20-b9f0-001c4f899616
overture_version: 5
status: held
lon: -112.77465419999999
lat: 37.88658925
eave_height_m: 4.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004400
anchor:
  lon: -112.77465419999999
  lat: 37.88658925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cc1e0d4c93315cc0a27664517df14240f53b5e9294315cc0a27664517df14240f53b5e9294315cc09245f5317af14240cc1e0d4c93315cc09245f5317af14240cc1e0d4c93315cc0a27664517df14240
  bbox:
  - -112.7746931
  - 37.8865416
  - -112.7746153
  - 37.8866369
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 83004400 — Ensign-Smith House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Ensign-Smith House c.1862/1872 addition, 96 N Main, Paragonah: long 1.5-story red-clay adobe vernacular double-pen + north square-cabin addition (5 bays, 3 rooms wide), front section c.50x17 ft, asymmetrical facade 3 openings original, half-windows second level, large gable-end fireplaces (north replaced by stove chimney), 12/8 facade windows original section, 6/6 addition, beaded/plain surrounds, battened door, rear lean-tos, frame post-office rooms SE, full-facade porch with chamfered posts, siding over deteriorated adobe north. Text Section 7 + Photo p.1 (south/west facades) viewed.

## Match decision

Nearest candidate aaa5dae2 (6.6 m, score 33.4, 72 m2, 6.8x10.5 m) aligned with NRHP point/address; long southern candidate rejected as neighbouring house. Footprint smaller than documented 50x17 ft front section, identity held.
Anchor = footprint ring vertex-mean (-112.77465419999999, 37.88658925),
never the NRHP point [-112.77475245599999, 37.88656468700003]. Footprint 72.0 m2, dist 6.6 m,
score 33.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 6.8 m. Eave 4.4/ridge 6.8 m from photo (1.5 story, half-windows upper); Overture height 3.0 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

5-bay long facade rhythm with half-windows at second level, full-facade porch entablature/chamfered square posts/rails, siding strips confined to north addition (removed facade-covering panel), rear lean-tos and frame post-office rooms SE differentiated, red-clay adobe with dark glass; panelised walls. Footprint remains smaller than documented front section - identity held, GERS unchanged, additions modelled adjacent as labelled inference.

## Judge reviews

# Judge review — 83004400 Ensign-Smith House (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 1/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/1/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 5-bay long facade, half-windows at second level and full-facade chamfered-post porch are absent; 72 m2 footprint is smaller than the documented c.50x17 ft front section alone, before the north addition.
footprintProblem: too-small

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Rematch/reconcile footprint: front section + north square-cabin addition + rear lean-tos cannot fit 6.8x10.5 m.
2. Add 5 bays/3 rooms-wide rhythm, 12/8 original and 6/6 addition sash, half-windows, battened door, full porch.
3. Show red-clay adobe (siding over north addition), gable-end fireplaces/stove chimney, frame post-office rooms SE.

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

Re-judge scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 72 m2 footprint smaller than documented c.50x17 ft front section alone; 5-bay facade/full porch not legible in render, lean-tos/post-office rooms messy.
footprintProblem: too-small
Regression check: No regression vs stage-3: half-windows and porch posts added, siding confined to north addition; footprint deficit unresolved.
