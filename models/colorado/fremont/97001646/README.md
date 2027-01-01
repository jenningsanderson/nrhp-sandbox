---
nrhp_ref: 97001646
name: Mount Saint Scholastica Academy, East Building
state: colorado
county: fremont
city: Canon City
address: 615 Pike Ave.
gers_id: c4a8de22-692e-4951-864e-8db650e937b1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.2421505625
lat: 38.447135162500004
eave_height_m: 6.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001646
sculpt: sculpt.py
anchor:
  lon: -105.2421505625
  lat: 38.447135162500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001948066f7e4f5ac06f826f9a3e394340d58beb29834f5ac00a19236d3e39434058f7d912834f5ac0ae56dc6e383943400d10165f7e4f5ac07e00529b38394340d16a92697e4f5ac0112a82493b394340662d05a47d4f5ac04de60e513b394340e3aa0da97d4f5ac0220505943c394340132c0e677e4f5ac0e748788c3c3943401948066f7e4f5ac06f826f9a3e394340
  bbox:
  - -105.2423806
  - 38.4470347
  - -105.2420435
  - 38.447223
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001646 — Mount Saint Scholastica Academy, East Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; academy cupola, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Benches of handhewn stone and concrete are next to the building. The 62 by 72 foot, East Building is two stories with a raised basement and an attic story, creating four floors of useable space. The building has red brick walls and a locally quarried, rock-faced sandstone foundation. The hipped roof, covered with asphalt shingles, has a plain, boxed cornice with dentilling below. On each slope of the roof is a centrally located, small, hipped roof dormer faced with wooden fishscale shingles. Three brick chimneys with corbelled caps pierce the roof—two on the north slope and one on the west.

## Match decision

Chosen GERS `c4a8de22-692e-4951-864e-8db650e937b1` v3, score 90.0, dist 0.0 m,
area 527 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 527m2 margin 69.5.
Anchor = footprint ring vertex-mean (-105.2421505625, 38.447135162500004), never the NRHP point [-105.24211179099996, 38.44714735400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×19.1 m block on footprint axes
   (u at 1.4°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; academy cupola, porch.

Heights eave 6.8 m / total 12.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone/brick walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 97001646 Mount Saint Scholastica Academy, East Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/3/4.5 = 3.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: hip dormers, three chimneys and entry porch reduced to token cupola; rectangular windows arched
footprintProblem: none
