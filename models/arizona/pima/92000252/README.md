---
nrhp_ref: '92000252'
name: Dodson--Esquivel House
state: arizona
county: pima
city: Tucson
address: 1004 W. Alameda St.
gers_id: 2859e2d8-2170-4257-a895-2f266736a650
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest, corner convergence'
lon: -110.9890607
lat: 32.23159923
eave_height_m: 4.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000252
sculpt: sculpt.py
anchor:
  lon: -110.9890607
  lat: 32.23159923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000022846964cbf5bc09f5912a0a61d40409785c0db4dbf5bc05d6a847ea61d40409757aeb74dbf5bc0cbd0c2afa21d4040ebff1ce64bbf5bc083386ae0a21d40401bb2cb014cbf5bc09940b6d1a51d404032ace28d4cbf5bc022c89cc2a51d4040022846964cbf5bc09f5912a0a61d4040
  bbox:
  - -110.9891271
  - 32.2315273
  - -110.9890075
  - 32.2316475
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest, corner convergence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000252 — Dodson--Esquivel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. c.1921 Spanish Colonial Revival stuccoed brick house, parapet walls capped with red pressed-metal tile-like material, asymmetrical facade, U plan about rear patio, bedroom wing projecting south with partial hip pressed-metal roof, Moorish cast-concrete surround on Grande Ave living-room window on spiral columns, pent roof over Alameda front door, ornamental urns on parapets, pine casement windows.

## Match decision

nearest 13.4m area 125.6m2 NW of point = NW corner Grande/Alameda as documented; score 26.6, assumptive nearest <=25m, identity_held. South neighbour rejected: wrong side of Alameda. Chosen GERS `2859e2d8-2170-4257-a895-2f266736a650` v2, score 26.6, dist 13.4 m,
area 125.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.9890607, 32.23159923), never the NRHP point (-110.98897323499995, 32.231415405000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13×11 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3/3/3/4/2.5, assumptive identity cap unfixable): south bedroom hip wing moved inside footprint bbox; Moorish surround rebuilt as open frame (pilasters/lintel/sill, spiral columns flanking) with window legible in front plane; ornate central parapet crest added (photo); rear patio wall + gate close the U. Regression vs stage-3: parapet cap band, urns, pent roof unchanged.

Palette wall [0.88, 0.82, 0.7, 1] / roof [0.58, 0.28, 0.18, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 4.3 m / total 5.4 m — Eave 4.3m/total 5.4m: one tall story + parapet/hip wing, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 92000252 Dodson--Esquivel House

Scores: 3/3/3/4/2.5 = 3.10
Verdict: HELD
Largest discrepancy: assumptive nearest identity (26.6, 13.4 m) and the south bedroom hip wing extends beyond the modelled footprint bbox
footprintProblem: wrong-building

## Critique
Parapet stucco house, red pressed-metal cap band, hip-roofed wing, pent roof over Alameda door, parapet urns and Moorish-surround window with spiral columns are attempted. The trim surround box obscures that defining window, the ornate central parapet crest in the photo is missing, U/rear patio is weak, and wing geometry protrudes outside the footprint frame. Footprint capped assumptive.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: urns documented; bowtie at Moorish window is partly geometry (surround box over opening), not only painter-sort. Flat roof pale inset, dark glass; no unevidenced chimney/dormer/signage. Bbox-over-notch check fails for wing.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest identity (26.6, 13.4 m); footprint capped despite the fixed wing and Moorish window
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

South bedroom hip wing is now inside the footprint bbox, the Moorish surround is an open frame with spiral columns flanking a legible window, the ornate central parapet crest from the photo is added, and a rear patio wall/gate close the U. Parapet stucco, red pressed-metal cap, pent roof and urns remain documented. Assumptive identity cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, surround box over the opening and bbox protrusion are both fixed; urns/crest documented, bowties painter-sort. No unevidenced chimney/dormer/signage.
