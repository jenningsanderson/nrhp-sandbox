---
nrhp_ref: '71000844'
name: Piute County Courthouse
state: utah
county: piute
city: Junction
address: Main St. at Center St.
gers_id: 6623b0a1-5b56-43f9-abda-52f454c954b2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.22043553750001
lat: 38.2373255625
eave_height_m: 7.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000844
anchor:
  lon: -112.22043553750001
  lat: 38.2373255625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005c2a25ba1d0e5cc09161156f641e4340f1d2f2a81d0e5cc089ff852f5d1e4340e7c017cb190e5cc03b342c465d1e4340051fdece190e5cc06ab290ca5e1e43404681994a1a0e5cc0ac730cc85e1e43404c9d91521a0e5cc01532fc4c621e4340aab3ffa61c0e5cc0c838903f621e4340273108ac1c0e5cc0a39ef474641e43405c2a25ba1d0e5cc09161156f641e4340
  bbox:
  - -112.2205644
  - 38.2372188
  - -112.2203243
  - 38.2374407
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000844 — Piute County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Piute County Courthouse, red-burnt brick on granite slabs, two full stories, small false towers in three corners and major tower on southeast, Edwardian style with arched windows/archways on both floors, exterior unaltered. Photo 1 viewed: SE tower with pyramidal roof and round window, central arched entrance, gabled centre bay with triple arched windows.

## Match decision

Top candidate 6623b0a1 score 90, point-in-footprint, 362 m2 L-plan, margin 67 over next. Accepted.
Anchor = footprint ring vertex-mean (-112.22043553750001, 38.2373255625),
never the NRHP point [-112.22051539099999, 38.23726459200003]. Footprint 362.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 13.2 m. Eave 7.0 m / total 13.2 m from nomination description + photo proportion; Overture height 5.0742082595825195 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

SE tower raised (walls to 11.4 m, steep pyramid cap to 14.6 m) with stacked arched openings, large tower arch and round windows; three false corner towers raised with pyramidal caps; sweeping hip replaced by panelized main/NW-wing gable roofs; projecting gabled centre bay with triple arched windows and central arched entrance at photo scale (replacing floating gablet); red-burnt brick with granite plinth/bands, L-plan plinth.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Piute County Courthouse (71000844)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: The dominant SE tower and two-story arched Edwardian facade collapse into a low, hip-roofed slab with squat corner caps; the photo tower rises well clear of the main roof with a steep pyramidal cap and round window.
footprintProblem: none

## Fix instructions

Rebuild massing around a tall SE tower (steep pyramid cap, round window, arched openings stacked by floor) and three smaller false corner towers; replace the single sweeping hip with the documented roof/gabled centre bay; add regular tall arched windows/archways on both floors and the central arched entrance at photo scale; recolour walls red-burnt brick with granite/trim contrast instead of uniform pale beige.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Main roof still reads as one dominant dark slab and the SE tower does not rise clear of it at photo proportion; centre gabled bay/triple arches are not legible in the render, and several arched openings show white triangular shards.
footprintProblem: none
Regression check: Improved vs stage-3 (red brick, raised corner towers, regular arched bays, dark glass); no silhouette regression, but panel/shard artefacts in openings remain a detail defect.
