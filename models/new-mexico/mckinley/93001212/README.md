---
nrhp_ref: '93001212'
name: Herman's, Roy T., Garage and Service Station
state: new-mexico
county: mckinley
city: Thoreau
address: NM 122, 150 yds. W of I-40 exit
gers_id: 8d372dd0-35a1-474c-bced-64aa24554d87
overture_version: 1
status: finished
held_reason: null
lon: -108.22622307
lat: 35.39775606
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001212
sculpt: sculpt.py
anchor:
  lon: -108.22622307
  lat: 35.39775606
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002db1321a790e5bc09fdf9cb6ebb241400e78aa8d7b0e5bc0ce77a686ecb24140d8333ad67b0e5bc0e7d95141eab24140f73878cb7a0e5bc0478666e8e9b241405cb9cd0a7b0e5bc084aa871ee7b24140d3d85e0b7a0e5bc0844e63d6e6b241404bde4ac0790e5bc03bf25190e9b24140f76cc262790e5bc0b8414871e9b241402db1321a790e5bc09fdf9cb6ebb24140
  bbox:
  - -108.2263084
  - 35.3976696
  - -108.2261415
  - 35.3978432
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001212 — Herman's, Roy T., Garage and Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1935 Standard Oil station moved to Thoreau, one-story hipped/flat roofs, metal plate/stucco walls white enamel red/blue stripes, large fixed windows flanking commercial door, broad hipped canopy over service lane to pump island on two metal poles, roof sign, late-1940s pumps. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `8d372dd0-35a1-474c-bced-64aa24554d87` v1, score 13.4, dist 149.5 m,
area 165.4 m², sources OpenStreetMap, Overture name "Herman's Garage".
reassigned by name: 'Herman's Garage' candidate 149.5m from point; nearest 'Red Mountain Market and Deli' (15.6m) and 'Johnnie's Inn' rejected as different businesses; 165m2 incl. canopy vs 35x25ft building.
Anchor = footprint ring vertex-mean (-108.22622307, 35.39775606), never the NRHP point
(-108.22476794999994, 35.39720169900005).
Footprint problem: NRHP point ~150m off; identity by OSM name.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11×9 m main block on footprint axes
   (u at 180°, front at +v, centre offset 1.0,0.7), roof hip, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 2 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: broad hipped canopy with fascia on two poles replacing flat slab, dark fixed windows (solid red fixed; red confined to stripe/pumps/sign letters), pumps with faces/globes, roof sign panel+bars. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.
