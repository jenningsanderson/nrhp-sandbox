---
nrhp_ref: '87002578'
name: Southern Pacific Railroad Depot
state: arizona
county: graham
city: Safford
address: 808 Central
gers_id: 954119af-832e-4d62-8948-afd7c5784cea
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71165187
lat: 32.83107446
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002578
sculpt: sculpt.py
anchor:
  lon: -109.71165187
  lat: 32.83107446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004dce9a698c6d5bc0fe09d39c616a40402d16759c916d5bc0e6c704a1616a4040f775e09c916d5bc05e8e0d935f6a404059ef81678c6d5bc076d0db8e5f6a404059ef81678c6d5bc0827e95325f6a4040010fb166896d5bc0c33f11305f6a404037af4566896d5bc0b791578c5f6a40401f420180886d5bc022d2808b5f6a40408b822a7f886d5bc03fcb4e9a616a4040cb9c2e8b896d5bc0d48a259b616a4040cb9c2e8b896d5bc0ec2818df616a40404dce9a698c6d5bc015a8c5e0616a40404dce9a698c6d5bc0fe09d39c616a4040
  bbox:
  - -109.7120125
  - 32.8310299
  - -109.7114561
  - 32.831112
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002578 — Southern Pacific Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1919 Spanish Colonial Revival depot, wood frame stucco 100x25ft, hip roof asbestos tile boxed cornice, double-hung windows, double doors with transom, portico five pillars two engaged under hipped roof, signage; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `954119af-832e-4d62-8948-afd7c5784cea` v2, score 39.1, dist 13.6 m,
area 396.3 m², name 'Safford Railroad Station', sources OpenStreetMap, Microsoft ML Buildings.
footprint 52m long includes platform/portico extent; main block modelled within
Anchor = footprint ring vertex-mean (-109.71165187, 32.83107446), never the NRHP point
(-109.71215772999994, 32.831096924000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 52.0×9.1 m block on footprint axes (u at -0.3°),
   hip roof, eave 3.8 m / total 5.6 m.
2. Openings/features: 7-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   1 chimney(s), cornice band, sign; lettering not modelled.
5. Fix round (stage-5): modelled at documented 100x25 ft (was 52 m); attached central portico, five pillars (three free, two engaged) under hipped roof, sign band, double doors; unevidenced chimney removed. Modelled block 30.5x7.6 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.8, 0.72, 0.6, 1] / roof [0.55, 0.36, 0.28, 1], texture stucco, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002578 Southern Pacific Railroad Depot (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/1/3/2 = 2.00
Verdict: HELD
Largest discrepancy: 52.0 m modelled length for a 100x25 ft (30.5x7.6 m) depot — footprint includes platform/portico extent — and the five portico pillars float detached far from the building
footprintProblem: too-big

Evidence: 1919 Spanish Colonial Revival stucco depot, hip roof, double doors with transom, portico of five pillars (two engaged) under hipped roof, signage. Render is a long shallow hip slab with tiny sparse openings, no portico roof, no signage. Stucco/roof palette plausible. Detail: model main block at form length, attach portico, add sign band (lettering optional).

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: central portico, five pillars and sign band do not read — roof notch on far elevation, sparse openings, block centred inside platform/portico footprint extent
footprintProblem: too-big

Documented 100x25 ft length (was 52 m) and attached pillars fix the worst stage-3 defects. Spanish Colonial portico/signage identity remains token; stucco/red roof palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
