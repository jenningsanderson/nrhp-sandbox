---
nrhp_ref: '99000272'
name: Church of the Resurrection
state: north-carolina
county: mitchell
city: Little Switzerland
address: 302 High Ridge Rd.
gers_id: d43daa96-d61e-4b50-9b80-e1ed703f0525
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m score 31.6<34
lon: -82.0904329625
lat: 35.8506626375
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000272
  substitute_text: https://files.nc.gov/historic-preservation/nr/ML0008.pdf
sculpt: sculpt.py
anchor:
  lon: -82.0904329625
  lat: 35.8506626375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000063dd2eeac98554c055b65906e6ec41407a8f8e06cb8554c09769a09ee3ec4140ec33677dca8554c0e57cb1f7e2ec41402d7f19e7ca8554c02d2faf12e2ec4140f2dc312bca8554c00aa1832ee1ec4140810de3c9c98554c0f8771101e2ec4140a02cc60ac88554c03a877ce1dfec4140ee9e97e5c68554c02d8bd35ae2ec414063dd2eeac98554c055b65906e6ec4140
  bbox:
  - -82.0905167
  - 35.8505823
  - -82.0902647
  - 35.8507698
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m score 31.6<34
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000272 — Church of the Resurrection

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://files.nc.gov/historic-preservation/nr/ML0008.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

1912-13 one-story cruciform/T-plan Episcopal summer chapel, native hemlock/chestnut board-and-batten all elevations, stone foundation; nave + NE/SW transepts with front gables either side of nave, chancel/sanctuary, vestry NE rear + kitchen SW rear; main front-gabled roof, overhanging eaves, exposed rafter ends, fiberglass shingles (originally wood), no steeple; centered front steps/porch/double doors, white Latin cross above, bright-red cross-panel double doors; 1/1 windows symmetric: one either side entrance, three each nave side, transept fronts, triple group NE transept gable. Bell tower is separate site feature, not modeled. Front taken as NW long side (+v rotated) per nomination 'faced northwest' originally - flagged inference. Wall color: board-and-batten native wood, reported 'little red church' - muted red-brown used, inference flagged.

## Match decision

Chosen GERS `d43daa96-d61e-4b50-9b80-e1ed703f0525` v2, score 31.6, dist 8.4 m,
area 234.2 m², candidate name None, sources OpenStreetMap, Microsoft ML Buildings.
score 31.6 (<34), dist 8.4m nearest, area 234.2m2, unnamed, margin 7.2 over 15.6m candidate; assumptive nearest <=25m, identity_held. Area larger than small chapel alone suggests footprint may include Geneva Hall/additions - footprint fit flagged.
Anchor = footprint ring vertex-mean (-82.0904329625, 35.8506626375), never the NRHP point
([-82.09041277199998, 35.85083976400006]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.9×14.4 m frame (u at -38°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.

Eave 3.9m, nave ridge 7.4m inferred from documented one-story cruciform with steep front gables; Overture height 4.69m near eave, not ridge. Palette WALL=[0.55, 0.38, 0.3, 1] ROOF=[0.36, 0.34, 0.33, 1] ACCENT=[0.72, 0.16, 0.14, 1],
texture clapboard. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Independent judge review — mitchell/99000272

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive footprint (score 31.6, unnamed, 234.2 m2) is oversize for the small cruciform chapel and may include Geneva Hall/additions; the ~171 m2 nave-plus-transept model does not trace that footprint, so identity/footprint fit cannot pass on text-only evidence.
footprintProblem: unsure-match

## Critique

Evidence: NPS PDFs not digitized; substitute NC HPO Section 7 text only, no photos viewed by sculptor or judge. Massing captures one-story cruciform/T plan, intersecting front gables, no steeple, and separate bell tower correctly omitted, but nave/transept roof intersections are bulky and front orientation is flagged inference. Openings are regular 1/1-like rectangles with centered red double door, yet four front windows and triple windows on both transept ends go beyond the documented one-either-side/three-per-nave-side and NE-transept triple group. Features include porch, steps, exposed rafter ends and white Latin cross, though the cross floats at the eave rather than reading on a gable. Muted red-brown board-and-batten is plausible from 'little red church' but color is inference and texture is clapboard, not board-and-batten; stone foundation band present.

## Regression and detail check

Regression/detail: stage-1 cruciform massing retained; stage-2/3 openings, cross, rafters and foundation add documented identity without irregular overlapping windows. Silhouette correctly has no steeple/statue-like finial; main detail risk is invented symmetry on unseen transept end.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.
