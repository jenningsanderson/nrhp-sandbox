---
nrhp_ref: '83002135'
name: Mouser Woodframe Grain Elevator/Collingwood Elevator
state: oklahoma
county: texas
city: Mouser
address: Off SR 136
gers_id: 4bc1bde0-96b1-413e-84d7-a18e961deb5d
overture_version: 1
status: finished
held_reason: null
lon: -101.41668705
lat: 36.87071437
eave_height_m: 13.5
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002135
sculpt: sculpt.py
anchor:
  lon: -101.41668705
  lat: 36.87071437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004a9462eca95a59c06b4eb91d756f42400da1ef13ac5a59c0a0336953756f42400da1ef13ac5a59c0cc6262f3716f42404a9462eca95a59c096abc4e1716f42404a9462eca95a59c06b4eb91d756f4240
  bbox:
  - -101.4167528
  - 36.8706629
  - -101.4166213
  - 36.870768
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 83002135 — Mouser Woodframe Grain Elevator/Collingwood Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1928 Mouser/Collingwood wood elevator, metal siding, stepped gable corrugated roof, horizontal support strips 3-4 ft apart; loft single windows east/west, south (rail) loading bay, south single ground door + loading spout; east lean-to storage/machinery shed; unloading east-west, west covered entry double swinging doors, east open. Photos: tall headhouse, lean-to shed, stepped roofs.

## Match decision

Chosen GERS `4bc1bde0-96b1-413e-84d7-a18e961deb5d` v1, score 48.3, dist 10.4 m,
area 130.6 m², sources OpenStreetMap. named 'Mouser Woodframe Grain Elevator' score48.3 dist10.4 area130.6, 11.8x11.6m core+shed.
Anchor = footprint ring vertex-mean (-101.41668705, 36.87071437), never the NRHP point
(-101.41651492399996, 36.87062368200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×11.6 m block on footprint axes
   (u at 0°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.5 m / total 20.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002135 Mouser Woodframe Grain Elevator/Collingwood Elevator
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: footprint 11.8x11.6m core+shed vs elevator body; metal siding/support strips simplified pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Tall stepped-gable headhouse with horizontal strips, loft windows, south loading bay/spout, lean-to shed and covered entry matches photos; named Mouser score 48.3 identity confident.
Regression/detail check: Loft windows regular, strips regular, no spurious dormers/chimney.
