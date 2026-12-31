---
nrhp_ref: 99001096
name: Morrell, Lesley, Line Cabin and Corral
state: utah
county: wayne
city: Torrey
address: Confluence of Middle Desert Wash and Cathedral Valley
gers_id: 2c0b97b0-4196-40e7-8e60-5b6f571e28d2
overture_version: 2
status: held
lon: -111.36506526000001
lat: 38.48376206
eave_height_m: 2.5
total_height_m: 3.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001096
anchor:
  lon: -111.36506526000001
  lat: 38.48376206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003cc1feeb5cd75bc05d047c6dec3d4340123fb5b05dd75bc05d047c6dec3d4340123fb5b05dd75bc00b687d25eb3d43403cc1feeb5cd75bc00b687d25eb3d43403cc1feeb5cd75bc05d047c6dec3d4340
  bbox:
  - -111.3650934
  - 38.4837386
  - -111.3650465
  - 38.4837777
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 99001096 — Morrell, Lesley, Line Cabin and Corral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Lesley Morrell Line Cabin and Corral (1935, reassembled), Cathedral Valley, Capitol Reef. Section 7 + Photos pp.1,3 viewed. One-room one-story rectangular ~10x14ft squared logs half-lapped corners, rubble stone foundation, mortar chinking/battens, gabled roof + gable ends wood shingles, entry centered north, small 6-pane window east of entry, small square south window; corral 25ft away NOT modelled.

## Match decision

Identity-held: only candidate, named 'Morrell Cabin' sim 0.53, 17.7m2 4.1x4.3m size-convergent 10x14ft, but 90.9m from NRHP point (remote point offset). Name+size+isolation convergence. Anchor unverified.
Anchor = footprint ring vertex-mean (-111.36506526000001, 38.48376206), never the NRHP
point [-111.36589979499996, 38.48393848500007]. Footprint 17.7 m2, dist 90.9 m,
score 13.3, sources ['OpenStreetMap'], name 'Morrell Cabin'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 2.5 m, total 4.0 m. Eave 2.5/ridge 4.0m photo + plan; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Walls inset to documented 10x14 ft plan within trace; invented steps removed; gable ends shingled (accent gable + battens), dark squared logs with chinking, half-lapped corners, low rubble-stone foundation. Identity still named trace 90.9 m from NRHP point, anchor unverified. Regression/detail: north entry/window + south window retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 99001096 Morrell, Lesley, Line Cabin and Corral (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint-fit: 3/5

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: The ~10x14 ft (3.0x4.3 m) cabin is modelled filling the full 4.1x4.3 m trace, making it near-square and ~35% too wide; identity also rests on a named trace 90.9 m from the NRHP point.
footprintProblem: unsure-match

## Critique

- Gabled one-room log massing, centred north entry, small window east of entry and small south window follow Section 7; invented front steps are not in evidence.
- Gable ends in the photo are wood-shingled — modelled as plain pale wall; half-lapped corners, mortar chinking/battens and rubble-stone foundation are reduced to thin bands and a thick brown slab.
- Clapboard texture/pale colour do not read as squared weathered logs; roof is a plain steep brown gable.

## Fix instructions (next round)

- Inset walls to the documented 10x14 ft plan within the trace (or verify the trace is the cabin and record why it is wider); remove invented steps.
- Shingle the gable ends, darken squared-log material with chinking/battens, add half-lapped corners and a low rubble-stone foundation.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Wood-shingle roof and gable ends do not read: roof is a flat dark steep plane and gable battens are sparse vertical stripes, over a thick dark slab instead of a low rubble-stone foundation.
footprintProblem: unsure-match

- Walls inset to the documented 10x14 ft plan, invented steps removed, north entry/window and south square window correctly placed and regular; dark squared logs with chinking improved.
- Entry renders as double glazing; half-lapped corners are token dark posts. Identity still rests on the named trace 90.9 m from the NRHP point, anchor unverified.

Regression check: Stage-3 to stage-5: improvement (near-square pale block corrected to plan, steps gone, gables shingled in intent); no opening-regularity regression, but foundation/roof materials did not advance with the walls.
