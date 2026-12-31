---
nrhp_ref: '96000306'
name: Julian--Drew Building
state: arizona
county: pima
city: Tucson
address: 182 E. Broadway
gers_id: 9d043d41-08aa-45ec-9c32-4b0979a79db3
overture_version: 1
status: held
held_reason: 'identity_held: split footprint, modelled across both strips'
lon: -110.96641923
lat: 32.2209094
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000306
sculpt: sculpt.py
anchor:
  lon: -110.96641923
  lat: 32.2209094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004930d5ccdabd5bc0023f4fa84c1c40404930d5ccdabd5bc086a460d7401c4040386ff7cdd8bd5bc0809f71e1401c4040fcc973d8d8bd5bc0023f4fa84c1c40404930d5ccdabd5bc0023f4fa84c1c4040
  bbox:
  - -110.9664795
  - 32.2207288
  - -110.9663577
  - 32.2210894
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: split footprint, modelled across both strips'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000306 — Julian--Drew Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1917 Julian-Drew Building/Lewis Hotel, two-story early commercial with Neoclassical detail, lot 110x98ft, flat roof parapet, smooth pressed brick north/east with corbel string courses, large glass auto-showroom openings ground floor north/east in 11 bays, eight engaged second-floor columns with nine symmetrical windows, double-hung wood windows elsewhere, large bricked-in east auto doorway with flat arch/keystones.

## Match decision

score 90.0 point-in east strip 451.8m2; building split in Overture with adjacent Brick Box strip west, modelled documented ~27x30m block centred west toward combined strips; identity_held split footprint. Chosen GERS `9d043d41-08aa-45ec-9c32-4b0979a79db3` v1, score 90.0, dist 0.0 m,
area 451.8 m², sources ['OpenStreetMap']. Anchor = footprint ring vertex-mean
(-110.96641923, 32.2209094), never the NRHP point (-110.96647557799997, 32.22103651200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27×30 m modelled block on footprint axes
   (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.58, 0.34, 0.24, 1] / roof [0.72, 0.68, 0.6, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture brick.
Heights eave 8.6 m / total 9.4 m — Eave 8.6m/total 9.4m: two tall commercial stories + parapet, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 96000306 Julian--Drew Building

Scores: 4/4/3.5/4/3 = 3.70
Verdict: PASS
Largest discrepancy: building is split across two Overture strips; model is centred across both, so footprint fit is capped at 3
footprintProblem: complex

## Critique
Two-story pressed-brick commercial block, flat parapet roof, large showroom glass, nine second-floor windows with eight engaged columns, corbel bands, bricked east auto doorway and blank sign band match Section 7. Showroom bay count/columns are legible in opposite view; columns are wall-coloured and sign band is blank as required.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: bay rhythm regular, dark glass; bowties painter-sort. Flat roof pale inset; no unevidenced chimney/dormer/lettering. Split-footprint problem flagged complex.
