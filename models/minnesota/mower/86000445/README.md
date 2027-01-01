---
nrhp_ref: '86000445'
name: First State Bank of LeRoy
state: minnesota
county: mower
city: LeRoy
address: Main St. and Broadway
gers_id: e3088013-48e0-417b-9d9d-c3b635e1e738
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.504008
lat: 43.50995495
eave_height_m: 5.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000445
sculpt: sculpt.py
anchor:
  lon: -92.504008
  lat: 43.50995495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000067576b72422057c0198c118942c1454080d3bb783f2057c0e7655e5848c14540a91e1fe3402057c0d42247df49c1454090a2cedc432057c00749fa0f44c1454067576b72422057c0198c118942c14540
  bbox:
  - -92.504142
  - 43.509843
  - -92.503874
  - 43.5100669
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000445 — First State Bank of LeRoy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Purcell & Elmslie bank 25x61ft facing west, cream Roman brick, symmetrical front: large round brick arch flush above central recessed door/barrel vault, semicircular stained-glass sun window with P&E, two sets of three small square deeply-recessed windows flanking at ~4ft; south facade large high rectangular stained-glass window over eight small square windows; simple chamfered brick cornice, blue metal flashing, soldier courses. Photo viewed.

## Match decision

identity_held: nearest OSM candidate score32.2 dist7.8m area214m2 is inflated/merged vs documented 142m2 (adjacent building west in photo); 132m2 candidate south rejected across Broadway. Documented 7.6x18.6m block modelled within merged outline, rotated to street grid.
Chosen GERS `e3088013-48e0-417b-9d9d-c3b635e1e738` v1, score 32.2, dist 7.8 m, area 213.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-92.504008, 43.50995495), never the NRHP point [-92.50384441399996, 43.510091559000045].
Frame 7.6×18.6 m at 53.2°, front at +v, centre offset (0, 0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 5.6 m / total 6.3 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.84, 0.76, 0.6, 1], roof [0.25, 0.24, 0.23, 1], accent [0.3, 0.45, 0.45, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000445 First State Bank of LeRoy

Scores: 3/4/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: merged/inflated 214 m2 footprint vs documented 142 m2 bank, and the whole flat roof is rendered teal — blue metal is only flashing above a chamfered brick cornice, no parapet
footprintProblem: too-big

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: cream Roman brick 25x61 ft bank, large round arch over recessed central door, semicircular sun window, two sets of three small square windows flanking, south large high window over eight small squares. Model openings/arch/disc and cream brick are strong, but teal roof slab misstates materials/silhouette and the modelled block sits inside a merged outline with inferred placement.

Regression/detail check: Small square windows regular and documented (6 front, 8 south) — good. Silhouette flat top correct in form, wrong in colour; arch/sun-window detail present.
