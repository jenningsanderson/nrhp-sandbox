---
nrhp_ref: '99001294'
name: Indian Canyon Ranger Station
state: utah
county: duchesne
city: Duchesne
address: UT 33, Duchesne Ranger District
gers_id: 138171c4-6e48-439f-b0c8-9049601552d6
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.67683339999999
lat: 39.927126025
eave_height_m: 3.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001294
anchor:
  lon: -110.67683339999999
  lat: 39.927126025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5d2760250ab5bc06101a7d2aaf64340c5d2760250ab5bc0a703594fadf64340d0189c7752ab5bc0a703594fadf64340d0189c7752ab5bc0cc41d0d1aaf64340c5d2760250ab5bc06101a7d2aaf64340
  bbox:
  - -110.6769084
  - 39.927088
  - -110.6767584
  - 39.927164
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001294 — Indian Canyon Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Indian Canyon Ranger Station dwelling (1914), wood-frame sawed log-siding, approx 16x40 ft, fieldstone/mortar foundation, wood-shingle gable roof (green-painted) with shingles in gable ends, covered porch at NW corner inserted under main roof on 4x4 posts, north facade two widely spaced 4/4 double-hung windows, west single 4/4, rear two 4/4 + six-lite casement + shed-roofed rear porch, east two 4/4, painted brick chimney slightly east of centre, brown/cinnamon paint. Photo 1 viewed. Contributing barn/corral not modelled.

## Match decision

Nearest candidate 138171c4 dist 9.4 m, score 30.6, 108 m2 12.8x8.4 m rectangle: 12.8 m length matches 40 ft dwelling, width over-traced vs 16 ft (porch/ML trace), only rival 80 m away. Accepted under nearest<=25 m convergence, identity held for width.
Anchor = footprint ring vertex-mean (-110.67683339999999, 39.927126025),
never the NRHP point [-110.67679003999996, 39.927003221000064]. Footprint 107.5 m2,
dist 9.4 m, score 30.6, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.1 m, total 4.9 m. Eave 3.1 m / total 4.9 m from nomination description + photo proportion; Overture height None not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Modelled at documented 16x40 ft width (4.9 m) instead of the 8.4 m over-trace, flagged here; roof trimmed to a modest green-shingle gable with documented overhang only, green shingle gable ends, no planes flying past walls; NW porch inset under the main roof on 4x4 posts with deck and back-wall door; regular 4/4 windows per elevation (2 north widely spaced, 1 west, 2 east, rear set); brown/cinnamon log siding, fieldstone foundation, chimney slightly east of centre on the ridge.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Indian Canyon Ranger Station (99001294)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: A simple 16x40 ft brown log-sided dwelling becomes a pale box under a hugely overhanging, broken triangular green roof; the NW inset porch on posts and the two widely spaced 4/4 north windows do not read.
footprintProblem: too-big

## Fix instructions

Trim roof planes to a modest wood-shingle gable with documented overhang only (no planes flying past walls); narrow the modelled width toward 16 ft or explicitly flag the 12.8x8.4 m over-trace; inset the NW covered porch under the main roof on 4x4 posts; place regular 4/4 windows per elevation (2 north, 1 west, 2 east, rear set); recolour brown/cinnamon sawed log siding with fieldstone foundation, green shingles confined to roof/gable ends, chimney slightly east of centre.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Green gable roof is still too steep/large for the low 16x40 ft dwelling, NW inset porch is a small broken canopy rather than under-roof porch on posts, and 4/4 windows render as X/shard shapes; modelled width departs from over-traced footprint.
footprintProblem: too-big
Regression check: Improved vs stage-3 (brown log siding, trimmed roof, chimney seated); no massing regression, opening regularity still defective.
