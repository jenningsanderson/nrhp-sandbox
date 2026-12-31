---
nrhp_ref: '88002132'
name: Sabedra--Huerta House
state: arizona
county: pima
city: Tucson
address: 1036--1038 N. 13th Ave.
gers_id: 0191e48b-5cfb-41aa-89e6-7b702d8c5fa5
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: near-tie neighbour, nearest chosen'
lon: -110.97907543
lat: 32.2350586
eave_height_m: 5.6
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002132
sculpt: sculpt.py
anchor:
  lon: -110.97907543
  lat: 32.2350586
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005d67e844a7be5bc05fcc3bf3171e4040cdcea277aabe5bc04d614ac9171e404091121670aabe5bc00d78f41a161e4040a380a3d3a9be5bc048348122161e4040f16206cfa9be5bc0b4322b25151e40406f8dbe38a7be5bc08ae18f47151e40405d67e844a7be5bc05fcc3bf3171e4040
  bbox:
  - -110.9791545
  - 32.2350203
  - -110.9789564
  - 32.2351059
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: near-tie neighbour, nearest chosen'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002132 — Sabedra--Huerta House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1915 two-story exposed-adobe row house/triplex, Early Transitional, gable roof with exposed rafters, asphalt over wood shingle, rear shed-roof kitchen, basalt foundation, wood 2/2 double-hung windows, three entry doors alternating with windows, full window in each gable end, dormers removed (not modelled), no porch.

## Match decision

nearest score 33.3 dist 6.7m area 154.1m2 vs near-tie 33.1/173.8m2 south neighbour; chosen nearest, identity_held assumptive (margin 0.2). Chosen GERS `0191e48b-5cfb-41aa-89e6-7b702d8c5fa5` v2, score 33.3, dist 6.7 m,
area 154.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.97907543, 32.2350586), never the NRHP point (-110.97916514399998, 32.23497765500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×9 m modelled block on footprint axes
   (u at 180°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3.5/3/3.5/2.5, near-tie identity cap unfixable): basalt foundation recoloured accent-black -> dark roof/stone tone. Regression vs stage-3: gabled massing, door/window rhythm, rear shed, trim vigas unchanged; no porch/dormer/chimney invented.

Palette wall [0.62, 0.45, 0.32, 1] / roof [0.4, 0.36, 0.32, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture brick.
Heights eave 5.6 m / total 7.5 m — Eave 5.6m/total 7.5m: two stories + gable, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 88002132 Sabedra--Huerta House

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: near-tie identity: chosen nearest scores 33.3 vs 33.1 for the south neighbour (margin 0.2), assumptive
footprintProblem: wrong-building

## Critique
Two-story gabled adobe row house, three doors alternating with windows, gable-end windows, rear shed kitchen, exposed-rafter vigas and no porch/dormers (removed, correctly absent) match Section 7/photo, though the model is taller/more regular than the photo. Basalt foundation is painted with the dark-glass accent — accent-black misuse; should be stone/trim. Footprint capped for near-tie.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: bay rhythm regular, cross-gable intact, dark glass; bowties painter-sort. No unevidenced chimney/dormer/signage/porch. Rear shed roof attached, not roofless.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: near-tie identity: chosen nearest scores 33.3 vs 33.1 for the south neighbour (margin 0.2), assumptive
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Basalt foundation is now dark roof/stone tone, not accent-black glass, visible as a stone band in both views. Two-story gabled adobe row house, three doors alternating with windows, gable-end windows, rear shed kitchen and exposed-rafter vigas match Section 7/photo; model remains taller/more regular than photo. Near-tie identity cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3 only the foundation material changed; bay rhythm regular, bowties painter-sort. No unevidenced chimney/dormer/signage/porch; rear shed roof attached.
