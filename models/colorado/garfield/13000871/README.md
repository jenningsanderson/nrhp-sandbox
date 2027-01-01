---
nrhp_ref: 13000871
name: Nunns, John Herbert, House
state: colorado
county: garfield
city: Silt
address: 311 N. 7th St.
gers_id: b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.656586
lat: 39.5508005
eave_height_m: 3.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000871
sculpt: sculpt.py
anchor:
  lon: -107.656586
  lat: 39.5508005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009df3531c07ea5ac0429605137fc64340da8d3ee603ea5ac0429605137fc64340da8d3ee603ea5ac09488f02f82c643409df3531c07ea5ac09488f02f82c643409df3531c07ea5ac0429605137fc64340
  bbox:
  - -107.656684
  - 39.550753
  - -107.656488
  - 39.550848
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000871 — Nunns, John Herbert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized). No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Nunns built this frame house as a typical pyramidal-roof cottage for his family with the exception that it features a large cupola at the top of the roof rather than the more common truncated hipped roof. Although a circa-1991 small rear addition created a rectangular plan and additional living space, this alteration does not overly detract from the overall integrity of the house. To the south is a private residence built in 1980, and to the west is another private single dwelling built in 1910, which was originally a general store. 1908; 1991 addition (photos 1-10) - Contributing Building The Nunns House is a one-story hipped roof building with a rectangular plan, measures 28' x 44' and sits on a concrete foundation. A square cupola measuring approximately 6' x 6' sits at the top of the hipped roof. A hipped roof with asphalt shingles tops the cupola.

## Match decision

Chosen GERS `b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa` v2, score 38.4, dist 1.6 m,
area 178 m², sources OpenStreetMap, Microsoft ML Buildings. score 38.4 dist 1.6m area 178m2 margin 3.9.
Anchor = footprint ring vertex-mean (-107.656586, 39.5508005), never the NRHP point [-107.65657649099995, 39.55086224300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×10.5 m block on footprint axes
   (u at 0.0°, front at +v), pyramidal roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; .

Heights eave 3.6 m / total 8.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.52, 0.28, 0.21, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 13000871 Nunns, John Herbert, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/2/2.5 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: large central 6x6 cupola is small offset token; frame cottage given brick palette and footprint far exceeds 28x44ft plan
footprintProblem: too-big
