---
nrhp_ref: 80003959
name: Elsinore Sugar Factory
state: utah
county: sevier
city: Elsinore
address: E of Elsinore
gers_id: 4ece5e70-6c3f-4753-b383-70038301a72b
overture_version: 2
status: held
lon: -112.12396057142857
lat: 38.681669549999995
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003959.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003959.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003959
anchor:
  lon: -112.12396057142857
  lat: 38.681669549999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000390ebc5aee075cc0b1bfec9e3c57434056838b70ee075cc096372cb2425743405dd66949ec075cc061aea0c442574340cf328b50ec075cc04ef5bfb744574340b0b4e78dee075cc0efbe74a44457434068ee7c9aee075cc04640852348574340bb42c472f0075cc03a089513485743405b0c795ff0075cc0d2f3b8b942574340a3e9ec64f0075cc0d2f3b8b942574340e4935f50f0075cc0f30a9f083d574340792288f3f0075cc0768d96033d574340a8a624ebf0075cc083b751ae3a574340f794f7cced075cc0b26900ca3a5743409e91add3ed075cc02e3df5a33c574340390ebc5aee075cc0b1bfec9e3c574340
  bbox:
  - -112.1240815
  - 38.6814783
  - -112.1237968
  - 38.681889
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 80003959 — Elsinore Sugar Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Utah-Idaho Sugar warehouse (1910): large brick symmetrical rectangular gabled building, piers divide elevations into bays, brick corbelling cornice, segmental-arch openings, big gable-end doors. Office/rooming house is the separate extant building east, NOT modelled. NPS Text Sec.7 + Photos 1-4 viewed.

## Match decision

Nearest 25.5m (score 14.5), 579.2m2 irregular outline whose main N-S bar is the long warehouse; smaller rectangular candidate east converges as office/rooming house, corroborating complex layout; large SE candidate rejected as later industrial mass. Identity held.
Anchor = footprint ring vertex-mean (-112.12396057142857, 38.681669549999995), never the NRHP point [-112.12397578899999, 38.68124916600004].
Footprint 579.2 m2, dist 25.5 m, score 14.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.5 m, total 9.6 m. Eave 6.5m, ridge 9.6 from warehouse photo proportion; Overture ML 4.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): model trimmed from the merged 579 m2 trace to the symmetrical warehouse volume at photo proportion (tall steep gable, ~30x12.5 m); big segmental-arch gable doors, piers between regular arch bays, corbelled cornice, red-brown brick. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 2/2/2/2/2 = 2.00 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003959 Elsinore Sugar Factory (warehouse)

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Model is a very long, low, thin bar (~4:1) whereas the warehouse photos (p5/p7) show a tall gabled brick block roughly 2:1 with a big segmental-arch gable-end doorway; the irregular 579 m2 footprint appears to merge warehouse with adjoining/later mass.
footprintProblem: merged

## Fix instructions
1. Re-examine the footprint: model only the symmetrical rectangular warehouse volume; do not stretch it over the full irregular outline.
2. Raise eave/ridge to photo proportion (tall single volume, steep gable), add the large gable-end doors with segmental arch and small gable window.
3. Add piers dividing elevations into regular bays, segmental-arch openings in each bay, and brick corbelled cornice at the roofline.
4. Use red/brown brick material, not tan stucco; office/rooming house remains unmodelled as documented.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Warehouse massing/brick now read, but the big segmental-arch gable-end doorway is reduced to a small door and the model is trimmed well inside the merged 579 m2 footprint, so footprint fit/identity remain unresolved.
footprintProblem: merged
Regression check: Clear improvement over stage 3's long low bar (taller steep gable, regular pier bays, red-brown brick); no opening regression. Detail: corbelled cornice and gable window present, door arch under-scaled.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
