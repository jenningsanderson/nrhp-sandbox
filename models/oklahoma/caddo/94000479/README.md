---
nrhp_ref: '94000479'
name: Anadarko Armory
state: oklahoma
county: caddo
city: Anadarko
address: 700 W. Oklahoma St.
gers_id: 4d3879f8-2734-4c20-9326-5b08823f9171
overture_version: 4
status: finished
held_reason: null
lon: -98.25402402
lat: 35.07317638
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000479
sculpt: sculpt.py
anchor:
  lon: -98.25402402
  lat: 35.07317638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000d3a7c2d439058c09540ef3268894140849b8c2a439058c026df6c7363894140c4c02962479058c080e2b66c638941401dc4735b479058c0c7fbccb4588941400749fa0f449058c04479d5b958894140e9ea330c449058c04caa115553894140aa8317d83e9058c0b2e54b5e53894140c8e1dddb3e9058c09701672959894140d48cfb453f9058c002429028598941401b6a6f4b3f9058c02741c92e6289414081046ad63e9058c0bc00a02f628941409e6230da3e9058c0d1fc7b3a688941400d3a7c2d439058c09540ef3268894140
  bbox:
  - -98.2543569
  - 35.0728556
  - -98.2538353
  - 35.0734933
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

# 94000479 — Anadarko Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1935-37 WPA Anadarko Armory, one story red brick, 230ft N-S x 145ft E-W, T-plan: central barrel-roof drill hall, flat-roofed north/south wings and west garage/training wing, stepped parapets over north/south/east entries, projecting piers/pilasters with square cast-concrete caps, vertical brick panels above tall steel windows, east drill-hall vehicle door flanked by pier doors and window pairs, overhead doors in south/east/west-wing facades, flagpole over east entry, cornerstone/inscription panel. Photos 1-5 viewed.

## Match decision

Chosen GERS `4d3879f8-2734-4c20-9326-5b08823f9171` v4, score 90.0, dist 0.0 m,
area 2551.7 m², sources Microsoft ML Buildings, margin 87.7.
score 90.0 point-in-footprint; T-shaped outline 47.5x70.5m matches documented 145x230ft with narrower west wing, east block u-11.9..17.2.
Anchor = footprint ring vertex-mean (-98.25402402, 35.07317638), never the NRHP point
(-98.25433256499997, 35.07328561400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   u -30.3..17.2 m, v -35.5..35.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 5.2 m / total 8.8 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 94000479 Anadarko Armory
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-3 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: stepped entry parapets, inscription panel and overhead-door rhythm simplified.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 230x145ft T-plan, barrel drill hall, flat wings, piers/caps, tall steel windows and flagpole fit footprint/photos. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: barrel silhouette present; pilaster caps regular, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
