---
nrhp_ref: '82000857'
name: McClintock House
state: arkansas
county: lee
city: Marianna
address: 43 Magnolia
gers_id: 4d943c67-ce06-482a-8ab9-60ac80140536
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.76048558
lat: 34.7750356
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000857
sculpt: sculpt.py
anchor:
  lon: -90.76048558
  lat: 34.7750356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000096c91583acb056c06433d13131634140683d7c99a8b056c034af343a31634140f1db6b9ca8b056c0af06280d35634140d2297e42acb056c0744a9b05356341403149c043acb056c06191baf836634140a7a498cdadb056c00e935ff536634140b3c57fcbadb056c03fada23f346341408aa82e85acb056c0fdeb26423463414096c91583acb056c06433d13131634140
  bbox:
  - -90.7606081
  - 34.7749388
  - -90.7602905
  - 34.7751151
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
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

# 82000857 — McClintock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1912 Charles L. Thompson bungalow, weatherboard, low sweeping gable/hip roof enclosing full-length front porch on paired box columns over low brick balustrade with brick corner piers, broad dormer with long multi-paned casement group and low clipped gable, symmetrical window groups, front door set to one side. Photo in Text PDF viewed.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

4d943c67 score 90.0 point-in-footprint but 356.4m2 / 28.9x19.5m is oversize for this small bungalow - likely merged with neighbour/yard structures. Modelled house massing (16x13m) centred in footprint frame; footprint_problem merged/oversize flagged. Identity of point confident, footprint fit held.
Chosen GERS `4d943c67-ce06-482a-8ab9-60ac80140536` v4, score 90.0, dist 0.0 m, area 356.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.76048558, 34.77503560), never the NRHP point (-90.76049227399994, 34.775049108000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.9×19.5 m frame (u at 0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m from story count and text/photo proportion.
Palette wall [0.78, 0.74, 0.66, 1] roof [0.32, 0.3, 0.29, 1] accent [0.45, 0.28, 0.22, 1], texture weatherboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/82000857

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: oversize/merged footprint (356 m2, 28.9x19.5 m) with a 16x13 m house centred in it — placement/scale within the polygon is unverified
footprintProblem: merged

Low sweeping roof enclosing full-length porch, paired/box columns, brick corner piers and broad multi-paned dormer are present and photo-consistent in outline, but dormer is boxy/tall, porch balustrade is railing rather than low brick, front door is centred contrary to 'set to one side', and symmetrical window groups are generic. Identity: point confident (score 90.0), footprint merged/oversize.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
