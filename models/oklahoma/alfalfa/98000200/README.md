---
nrhp_ref: '98000200'
name: Hotel Cherokee
state: oklahoma
county: alfalfa
city: Cherokee
address: 117 W. Main
gers_id: 49e8e9e6-baf8-40ec-9938-03e8206df03e
overture_version: 2
status: finished
held_reason: null
lon: -98.35807485
lat: 36.7580342
eave_height_m: 13.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000200
sculpt: sculpt.py
anchor:
  lon: -98.35807485
  lat: 36.7580342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077aede97e99658c0b7b75b920361424071c0f8b3e99658c01e7e48090b6142401c74aecdeb9658c02a8826f50a614240226294b1eb9658c0c3c1397e0361424077aede97e99658c0b7b75b9203614240
  bbox:
  - -98.3581423
  - 36.7579191
  - -98.3580074
  - 36.7581493
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000200 — Hotel Cherokee

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1929 four-story brick Commercial hotel 39x84ft, south main facade five bays pilasters, central lobby entry + dining entry east, upper single 3x1 windows ranked, west eight bays paired windows, north three bays fire-escape doors, red/black brick corbelling bands, flat roof, sidewalk canopy in photo. Photos 1-4 viewed.

## Match decision

Chosen GERS `49e8e9e6-baf8-40ec-9938-03e8206df03e` v2, score 90.0, dist 0.0 m,
area 288.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint 288m2 12x25.4m vs documented 11.9x25.6m; confident.
Anchor = footprint ring vertex-mean (-98.35807485, 36.75803420), never the NRHP point
(-98.35807053799994, 36.75796861200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat-roof parapet per nomination.
2. Openings/features: south five bays, west/east eight bays, north ranks.
3. Refinement: canopy, corbel bands, pilasters, fire-escape landings; lettering not modelled.

Heights eave 13.2 m / total 13.9 m from nomination and photo
proportion. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 98000200 Hotel Cherokee
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 4/4/3.5/3.5/5 = 4.00
Verdict: PASS
Largest discrepancy: corbelled red/black brick bands and lobby/dining entries simplified; lettering absent.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four-story 39x84ft block exact vs footprint, five-bay south/west ranks, canopy, pilasters and fire-escape landings fit photos. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: flat parapet correct; canopy present, no spurious chimneys/dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
