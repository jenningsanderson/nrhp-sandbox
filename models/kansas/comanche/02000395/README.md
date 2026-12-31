---
nrhp_ref: 02000395
name: Comanche County Courthouse
state: kansas
county: comanche
city: Coldwater
address: 201 S. New York Ave.
gers_id: ca65db80-7156-4c7f-94f7-b526f9265fdb
overture_version: 2
status: finished
held_reason: null
lon: -99.32604036
lat: 37.26840167
eave_height_m: 13.2
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000395
sculpt: sculpt.py
anchor:
  lon: -99.32604036
  lat: 37.26840167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e1e2f269dfd458c04e017a2b5ca24240c9ce3692dfd458c0e3c0502c5ca24240e72cfd95dfd458c09cecb0d359a2424088dfa870dfd458c09cecb0d359a24240055db175dfd458c0633c94b256a24240c5beae70dcd458c03fc2d5a656a2424006802a6edcd458c050278f5d58a242400195e0c3dbd458c091e80a5b58a24240fb78e8bbdbd458c0774cdd955da24240423cb775dcd458c0358b61985da24240b99dc772dcd458c04cf509455fa242406465ea64dfd458c0706fc8505fa24240e1e2f269dfd458c04e017a2b5ca24240
  bbox:
  - -99.3261466
  - 37.2682694
  - -99.3259115
  - 37.2685338
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 06a96b1a-5fc6-4cf2-8952-8ab3995a5478
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000395 — Comanche County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read (OCR-degraded but bays/materials/entrances legible); Photos PDF rendered, exterior photo 1 viewed (west+south facades, pavilion, parapet, 4 window levels).

1927/28 Classical Revival four-story (raised ground + 3) buff-brick courthouse, dressed limestone sill course/window sills/lintels/cornice, simple parapet, composition flat roof, 11 bays on east/west facades and 5 bays on north/south, primary west entrance in projecting pavilion with paired columns ~7 ft bases, stepped parapet panel reading 'Comanche County' (lettering not modelled), tripartite 9/9 windows in pavilion, secondary north entrance with limestone hood, east ground-floor door, 12/12 courtroom windows with transoms on east second floor, 3/3 ground windows, 6/6 elsewhere. Section 7 read (poor OCR) and Photos PDF exterior photo 1 viewed.

## Match decision

Chosen ca65db80-7156-4c7f-94f7-b526f9265fdb v2 named 'Comanche County Courthouse', score 62.3, dist 2.2 m, area 544.0 m2, margin 60.7 over next candidate (20.7 m2 shed). Footprint 20.8x29.2 m with central east projection; 11-bay long facades N-S. Identity confidence high.
Anchor = footprint ring vertex-mean (-99.32604036, 37.26840167), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.3°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: bands/cornices, porch/stair/columns, foundation as documented; lettering not modelled.

Heights eave 13.2 m / total 14.1 m. Eave 13.2m/total 14.1m from four storeys in photo 1 + Section 7; Overture height 9.1m rejected as too low for ground+3 floors. OCR dimension line garbled, not relied on.
Palette wall [0.72, 0.58, 0.42, 1], roof [0.32, 0.32, 0.34, 1], accent [0.18, 0.22, 0.28, 1], texture brick.
Gaps/inference: Heights from photo proportion, not a legible dimension. East projection interpreted as courtroom wing massing. Antenna in photo not modelled. Lettering not modelled.

## Judge reviews

# Judge — 02000395 Comanche County Courthouse (independent judge, did not sculpt)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The prominent roof chimney (and antenna) visible in the nomination photo is missing, and the east projection is interpreted as a full-height courtroom wing without legible dimension evidence.
footprintProblem: none

Evidence checked: Section 7 text (OCR-degraded) and Photos PDF exterior pages in cache-ks1-3; candidate.gltf render. Wall colour is carried by texture.
Critique: Massing/roof 4 — raised ground plus three floors, flat composition roof, simple parapet, west pavilion with stepped panel. Openings/bays 4 — eleven bays E/W and five N/S over four levels, taller east courtroom windows, tripartite pavilion windows; sash divisions (3/3, 6/6, 12/12) not distinguishable and windows read narrow. Features 3 — paired columns on ~7 ft bases, inscription panel, north hood and steps; chimney/antenna omitted, lettering not modelled. Materials/color 4 — buff brick with limestone cornice/sill course. Footprint fit 4 — named footprint, score 62.3, central east projection retained; heights from photo proportion flagged.
Regression/detail check: Bay rhythm regular across all elevations, no overlapping windows; silhouette defect is the missing chimney, no invented spire/dormers/signage.
