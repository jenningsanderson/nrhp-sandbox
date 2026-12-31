---
nrhp_ref: '00000654'
name: Sayre Rock Island Depot
state: oklahoma
county: beckham
city: Sayre
address: 106 E. Poplar
gers_id: 315a42c1-998b-4317-8349-cf39b9dfa631
overture_version: 2
status: finished
held_reason: null
lon: -99.63910025
lat: 35.29314687
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000654
sculpt: sculpt.py
anchor:
  lon: -99.63910025
  lat: 35.29314687
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ea7b687ae4e858c085f6a05687a54140fa30d692e9e858c0bb7f2c4487a54140dcd20f8fe9e858c0f8753b5684a54140cd1da276e4e858c02d2dd96784a54140ea7b687ae4e858c085f6a05687a54140
  bbox:
  - -99.6392562
  - 35.2931011
  - -99.6389443
  - 35.2931927
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000654 — Sayre Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint 28.0x9.9m vs documented 83x24ft (25.3x7.3m) incl. dock/eaves, footprint fit to judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1927 one-story Italian Renaissance depot, 83x24ft, red brick lower walls + stucco upper divided by stone stringcourse, red ceramic tile gable-on-hip roof, wide open eaves, oversize brackets with stone drops, 6/1 and 4/1 windows flat heads stone sills, three glass/wood pedestrian doors with 3-light transoms on south (track) side, bay window ticket office projecting S and N with gabled tile roof, false half-timbering and SAYRE sign, freight doors both sides at west baggage end, red brick chimney stone cap west end north side, west elevation two 6/1 windows + Rock Island logo + gabled projection. Photos 1-3 viewed (south, east, southeast).

## Match decision

Chosen GERS `315a42c1-998b-4317-8349-cf39b9dfa631` v2, score 39.3, dist 0.7 m,
area 279.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.3, dist 0.7m, area 279.4m2, margin 27.7 over next; long E-W rectangle on north side of tracks fits depot; identity confident, footprint larger than documented walls (dock/eaves).
Anchor = footprint ring vertex-mean (-99.63910025, 35.29314687), never the NRHP point
(-99.63912269299999, 35.29309553100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.49°, u -14.13..14.13 m,
   v -4.95..4.94 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
   lettering not modelled.

Heights eave 3.9 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

## Judge reviews

# Judge — 00000654 Sayre Rock Island Depot
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: footprint 28.0x9.9m exceeds documented 83x24ft walls (25.3x7.3m); inset walls recover wall size but dock/eave extents and SAYRE/Rock Island lettering are only suggested
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long one-story depot massing, red tile gable-on-hip roof, projecting ticket-office bays both sides, chimney, brackets, brick lower band below stucco upper with stringcourse all match Section 7/photos. Door/window rhythm on track side is coded (three pedestrian doors, freight door west) though render painter-sorting makes some openings read as triangles; west logo/sign lettering absent. Identity confident (score 39.3, 0.7m).
Regression/detail check: Windows regular 6/1-4/1 proportions, no spurious dormers/spire; chimney and bay gables correct silhouette, signage blank band only.
