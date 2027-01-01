---
nrhp_ref: '88001418'
name: Clayton High School--Auditorium
state: oklahoma
county: pushmataha
city: Clayton
address: W. Pine St.
gers_id: 096de8ab-d114-41a0-a99c-66d902cb0b2e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.35477589
lat: 34.58943065
eave_height_m: 4.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001418
sculpt: sculpt.py
anchor:
  lon: -95.35477589
  lat: 34.58943065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005826570cb2d657c0d4827236784b4140de81f057b7d657c06f47382d784b41407e62ae56b7d657c08edce401764b4140737511f0b5d657c04d1b6904764b4140c15774ebb5d657c0bcd5ce8b6e4b4140561ae725b5d657c05095a58c6e4b4140c15a1025b5d657c0e6e4ea6c6d4b41403f96992db4d657c00f64986e6d4b414009f6042eb4d657c07a14538e6e4b41402d2e443db3d657c0a49300906e4b4140e04be141b3d657c035d99a08764b4140f806150bb2d657c0f3171f0b764b41405826570cb2d657c0d4827236784b4140
  bbox:
  - -95.3549404
  - 34.5892769
  - -95.3546169
  - 34.5896061
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001418 — Clayton High School--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

1936-37 Clayton High School Auditorium: single story T-shaped 98x98 ft, untooled/uncoursed native stone, flat roof with parapets capped with limestone blocks, recessed entryways, window placement by twos, Art Deco angular lines. Photos 150-A/150-B viewed.

## Match decision

Chosen GERS `096de8ab-d114-41a0-a99c-66d902cb0b2e` v2, score 90.0, dist 0.0 m,
area 615.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 615.2 m2, margin 60.8 over 2925 m2 complex neighbour (rejected); T-shaped outline bbox 29.6x36.4 m.
Anchor = footprint ring vertex-mean (-95.35477589, 34.58943065), never the NRHP point
(-95.35467869399997, 34.589555836000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×36.3 m on footprint axes
   (u at -179.8°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 4.8 m / total 5.9 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Rebuilt wall/roof junction on true T-plan; windows on real walls; `rounds/stage-5.gltf`. Awaiting re-judge.

## Judge reviews

# Judge review - 88001418 (independent judge, ok2-3/4, separate from sculptor)

Scores: 2/2/2/3/5 = 2.80
Verdict: HELD
Largest discrepancy: roof slab floats/overshoots walls and paired windows hang detached below eave - geometry broken in render
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

T footprint is exact (score 90, point-in) and stone/flat-roof/parapet intent is right, but candidate as rendered is not a coherent building: walls missing under roof, recessed entries and window-by-twos illegible. Regression/detail: this is a regression-class defect - fix wall/roof junction before any detail work.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/3/5 = 3.40
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. T-plan roof/window junction fixed on exact footprint; plain detail, mean below bar.
