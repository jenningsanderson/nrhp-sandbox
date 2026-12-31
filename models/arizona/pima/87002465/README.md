---
nrhp_ref: '87002465'
name: Lemmon Rock Lookout House
state: arizona
county: pima
city: Tucson
address: Coronado National Forest
gers_id: 75dc55d1-ad45-4b78-982c-8e9184a8f1ad
overture_version: 1
status: finished
held_reason: null
lon: -110.789393
lat: 32.4349238
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002465
sculpt: sculpt.py
anchor:
  lon: -110.789393
  lat: 32.4349238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000620fed6385b25bc07e141a2dac3740400391eae085b25bc09051f932ac374040f1530bdb85b25bc0201219b1aa374040e002bffc84b25bc0201219b1aa374040036674f684b25bc001971128ac374040620fed6385b25bc07e141a2dac374040
  bbox:
  - -110.7894213
  - 32.4348966
  - -110.7893654
  - 32.4349426
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002465 — Lemmon Rock Lookout House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text PDF not digitized (labelled); Photos PDF viewed. Small square wood lookout house on rock summit, steep pyramidal shingle roof with lightning rod, shutter/awning panels propped on diagonal brackets around window band, paneled door, horizontal siding.

## Match decision

score 47.8 dist 9.3m area 25.6m2 named Mt Lemmon Fire Lookout, name-sim 0.68; 5.3x5.1m fits lookout cab. Chosen GERS `75dc55d1-ad45-4b78-982c-8e9184a8f1ad` v1, score 47.8, dist 9.3 m,
area 25.6 m², sources ['OpenStreetMap']. Anchor = footprint ring vertex-mean
(-110.789393, 32.4349238), never the NRHP point (-110.78950103199998, 32.43499196600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.1×5.0 m modelled block on footprint axes
   (u at 180°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.72, 0.68, 0.6, 1] / roof [0.32, 0.28, 0.24, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture clapboard.
Heights eave 3.2 m / total 5.6 m — Eave 3.2m/total 5.6m incl. pyramid roof + rod, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 87002465 Lemmon Rock Lookout House

Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: propped shutter/awning panels are modelled as flat horizontal slabs, not diagonal-bracketed panels, and partly obscure the window band
footprintProblem: none

## Critique
Evidence is photos only — nomination text not digitized, labelled honestly. Square cab on the named Mt Lemmon Fire Lookout footprint (5.3x5.1 m), steep pyramidal shingle roof, lightning rod, paneled door, window band and horizontal-siding palette (sculpt.py) match the photo. Awnings read as a second flat roof rather than propped shutters on diagonal brackets.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: openings regular, dark glass; bowties are painter-sort artifacts. No chimney/dormer/signage invented; pyramid silhouette intact; steps attached. Palette documented from photo/sculpt.py, wall texture ignored by renderer.
