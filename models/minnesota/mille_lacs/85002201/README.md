---
nrhp_ref: '85002201'
name: Milaca Municipal Hall
state: minnesota
county: mille_lacs
city: Milaca
address: 145 Central Ave, S.
gers_id: 50da0a7e-c232-4ff0-b886-f11c8c1c8d3d
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: one-of-several, margin 1.4'
lon: -93.65099478
lat: 45.7540312
eave_height_m: 5.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002201
sculpt: sculpt.py
anchor:
  lon: -93.65099478
  lat: 45.7540312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000987f9994a76957c0c7478b3386e04640135e279aac6957c0b66c08e984e04640436f9637ac6957c01de2c4fc81e04640fe309d31a76957c02ebd474783e04640987f9994a76957c0c7478b3386e04640
  bbox:
  - -93.6511598
  - 45.7539669
  - -93.6508297
  - 45.7540955
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: one-of-several, margin 1.4'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002201 — Milaca Municipal Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 WPA Milaca Municipal Hall, one story rectangular approx40x60ft, fieldstone foundation/exterior walls, poured concrete entry steps/sill/roof coping/belt course above stone foundation, central entry to auditorium, rear ca.1890 brick fire hall approx30x60ft 2x6 bays incorporated. Photo looking southeast viewed: central projecting arched entry bay, stepped parapet, flat roof, paired windows.

## Match decision

Chosen GERS `50da0a7e-c232-4ff0-b886-f11c8c1c8d3d` v1, score 36.9, dist 3.1 m,
area 244.3 m², sources ['OpenStreetMap']. Choose 50da0a7e score36.9 dist3.1m area244.3m2 24.2x10.0m (front fieldstone hall); margin1.4 over a2bad98d 375.7m2 north polygon interpreted as rear fire-hall/separate footprint, not modelled - identity_held, one-of-several risk.
Anchor = footprint ring vertex-mean (-93.65099478, 45.75403120), never the NRHP point [-93.65082028699999, 45.75411157100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×10.0 m extent on footprint axes (u at 10.4°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 5.2 m / total 6.4 m from nomination form and photo
proportion. Wall [0.48, 0.42, 0.36, 1], roof [0.36, 0.34, 0.32, 1], accent [0.82, 0.78, 0.68, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 85002201

Scores: 3/2/3/2/2 = 2.4
Verdict: HELD
Largest discrepancy: rear ca.1890 brick fire hall is a separate footprint and is not modelled; fieldstone texture does not read
footprintProblem: one-of-several

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

One-storey rectangular flat-roof hall, central projecting arched entry, stepped parapet, concrete coping/belt and plaque panel match the WPA front hall in massing. Paired windows are sparse in render and smooth beige walls lose the fieldstone identity. Regression/detail: openings regular where present, entry arch/parapet silhouette correct, no invented chimney emphasis; stone material and paired-window rhythm need work, and the omitted fire hall must stay flagged.
