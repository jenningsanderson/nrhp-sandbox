---
nrhp_ref: 10001175
name: Kanab Post Office
state: utah
county: kane
city: Kanab
address: 22 N Main St
gers_id: 4a37528b-ac30-4d42-affe-faeb4bdc16a1
overture_version: 1
status: held
lon: -112.52831355000001
lat: 37.04858735
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001175
anchor:
  lon: -112.52831355000001
  lat: 37.04858735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003175fcbcce215cc0ad985b6b398642409bac510fd1215cc0ef59d76839864240a7cd380dd1215cc0ba66f2cd368642402b5904b5ce215cc04f26c9ce368642403175fcbcce215cc0ad985b6b39864240
  bbox:
  - -112.528385
  - 37.0485475
  - -112.5282414
  - 37.0486273
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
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

# 10001175 — Kanab Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Kanab Post Office, 22 N Main: 2-story red-orange brick commercial block, rock-face ashlar sandstone foundation and facade corner/entrance accents, symmetrical west storefront with recessed door/transom, full-width wood cornice, cascading brick parapet, segmental-arched upper windows with rowlock courses, rust-red doors/trim, tan stucco; 1-story c.1940 concrete-block annex south (salmon/tan, cascading parapet, storefront window+door west, 3x3 window sets south). Footprints 20x40ft main + 10x40ft annex. Text Section 7 viewed; Photos PDF returned placeholder PNG (not digitized).

## Match decision

Nearest candidate 4a37528b (7.4 m, score 32.6, 111 m2, 12.8x8.8 m): area/dims exactly match 20x40 + 10x40 ft combined footprint (111 m2); margin over merged neighbours. Nearest <=25 m with size convergence.
Anchor = footprint ring vertex-mean (-112.52831355000001, 37.04858735),
never the NRHP point [-112.52834508799998, 37.04848085100008]. Footprint 111.3 m2, dist 7.4 m,
score 32.6, sources ['OpenStreetMap'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 8.4 m. Two-story parapet eave 7.2/total 8.4, annex 3.8 m from Section 7/photos in text (Photos PDF not digitized - PNG placeholder); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Symmetrical west facade with recessed entrance frame/transom, full-width wood cornice, segmental-arched upper sash with rowlock trim, solid stepped cascading parapets on main block and annex (replacing lattice read), rock-face foundation band and corner accents; annex west storefront door/window, salmon/tan band and 3x3 south window grids; rust-red accent, panelised walls. Judged from Section 7 (Photos not digitized) - unchanged.

## Judge reviews

# Judge review — 10001175 Kanab Post Office (kane County, Utah)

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
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: West storefront identity absent: recessed door/transom, full-width wood cornice, segmental-arched upper windows and cascading parapet do not read (parapet renders as lattice); judged from Section 7 only, Photos PDF not digitized.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Build symmetrical west facade with recessed entrance, transom, cornice and segmental-arched upper sash with rowlock courses.
2. Model annex as salmon/tan concrete block with its own cascading parapet, west storefront and 3x3 south windows.
3. Replace lattice parapet with solid cascading brick; add rock-face ashlar foundation/corner accents.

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

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: West storefront/segmental-arched upper windows not legible in render (visible elevations sparse); judged from Section 7 only, Photos not digitized.
footprintProblem: none
Regression check: No regression vs stage-3: lattice parapet replaced by solid stepped parapets, annex 3x3 grids added, windows regular where present.
