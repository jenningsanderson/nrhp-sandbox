---
nrhp_ref: 81000074
name: Henniker Town Hall
state: new-hampshire
county: merrimack
city: Henniker
address: Depot Hill Rd.
gers_id: f1b23fea-bfc3-4aa2-b794-fe15dcdba03c
overture_version: 2
status: finished
lon: -71.82202075000001
lat: 43.175305825
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000074
sculpt: sculpt.py
anchor:
  lon: -71.82202075000001
  lat: 43.175305825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c9343fa399f451c0014812297296454008e412479ef451c07ef32c52729645404abc97569ef451c027440aaf6e9645400b0dc4b299f451c015d918856e964540c9343fa399f451c00148122972964540
  bbox:
  - -71.8221642
  - 43.1752478
  - -71.8218773
  - 43.1753638
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000074 — Henniker Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1786-87 meetinghouse/town hall: 2-storey flank-gabled 7-bay (later 5 paired-bay) wood-frame clapboard rectangle E-W, 1.5-storey enclosed porches at east/west ends; 1887 Queen Anne modernisation: entrance moved to east porch (gabled profile on main axis, reproduction round-headed pulpit window over doors, 1/1 sash in stepped-back stair extensions), west porch hipped, north/south walls five panels of paired narrow 1/1 sash linked under hood-moulds with shingled spandrels, dentilled/box cornices with returns, two stove chimneys near west wall. Photo 1 (east+south) viewed.

## Match decision

confident reassignment: REJECTED top candidate ebb1082a 628m2 'Center for Educational Innovation' at 14.3m by name/size (modern campus block); chosen named 'Henniker Town Hall' 280m2 23.2x12.8m, score 25.0, dist 47.7m, exact name + meetinghouse rectangle scale converge (25-50m with name convergence). Chosen GERS `f1b23fea-bfc3-4aa2-b794-fe15dcdba03c` v2, score 25.0,
dist 47.7 m, area 280 m². Anchor = footprint ring
vertex-mean (-71.82202075000001, 43.175305825), never the NRHP point [-71.82247277199997, 43.17573099700007].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 7.0m/total 10.4m: two storeys + steep flank gable from Photo 1; Overture height 5.37m is ML underestimate, not used. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 81000074 Henniker Town Hall
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/4 = 3.80
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Two stove chimneys rise to 11.2m, well above the 10.4m ridge/total; shorten them to small stacks just clearing the roof.
footprintProblem: none

Exact-name reassignment is convincing: 23.2x12.8m meetinghouse rectangle versus the rejected 628m2 campus block, and the model fills it with main block plus east/west porches.
Flank gable, gabled east entrance porch, hipped west porch and stepped stair extensions match the 1887 form in text and photo.
Five paired-bay panels with shingled spandrels and hood moulds on both long walls reproduce the Queen Anne modernisation; east round-headed pulpit window is present.
Dentilled cornice is reduced to a box band and west-porch openings are sparse, but white clapboard/dark roof palette is right.
