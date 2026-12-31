---
nrhp_ref: 99000268
name: Rollinsford Town Hall
state: new-hampshire
county: strafford
city: Rollinsford
address: 667 Main St.
gers_id: 141b7069-ae71-42e9-b34f-e99cfaf1318a
overture_version: 2
status: finished
lon: -70.82107765
lat: 43.235617325
eave_height_m: 9.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000268
sculpt: sculpt.py
anchor:
  lon: -70.82107765
  lat: 43.235617325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c24c67c8ab451c01361c3d32b9e4540998d846c8fb451c085f4caab299e4540c3f8c4958eb451c0b13d6997259e4540668f06a689b451c0aaea8abe279e45403c24c67c8ab451c01361c3d32b9e4540
  bbox:
  - -70.8212539
  - 43.2355222
  - -70.8209014
  - 43.2357125
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 09e7c0fa-a9ec-40b9-84c7-bf1cfb5ec4d7
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000268 — Rollinsford Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1893 two-story wood-frame town hall 80ft2in x 46ft3in E-W, vinyl/clapboard, hipped asphalt roof, high brick foundation; tall square NE-corner tower projecting 18in, steep pyramidal roof/metal finial, belfry louvered shutters+reeded Ionic pilasters, round clock-dial panels (never installed), paired brackets/deep cornice, paired 8/1 windows at auditorium+balcony levels with 1893 tablet between; gable porch on brick plinths, Ionic columns/antae, lunette with spindles, six granite steps+ramp, recessed entry; broad gable dormers N/E/S (E three windows, N/S two), chimneys at N dormer ridge + NW; N facade doubled windows NW corner, singles+inserted triple group, 1st 8/1, 2nd 1/1+transoms; E stepped stair triple, doubled S corner, basement garage/wagon door + segmental-arch basement door; S six 2nd/seven 1st windows; W two+two windows, centre exit door. Photos 1 (N+E tower/porch/dormers) and 3 (E tower/garage) viewed.

## Match decision

Chosen GERS `141b7069-ae71-42e9-b34f-e99cfaf1318a` v2, score 115.0, dist 0.0 m,
area 363.8 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 115.0, point-in-footprint, name-sim 1.00 'Rollinsford Town Hall', area 363.8m2, footprint 25.5x14.4m vs nomination 24.4x14.1m.
Anchor = footprint ring vertex-mean (-70.82107765, 43.235617325), never the NRHP point
(-70.82100460499998, 43.23565064400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 16.6°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers, porch/steps, discs/turrets
   as documented; lettering not modelled.

Eave 9.0m/main ridge 12.0m/tower total 19.5m from two stories+auditorium+high foundation and photo proportions; Overture height 9.51m corroborates eave. Gaps/inference are flagged in the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 99000268 Rollinsford Town Hall
Judge agent: separate judge
Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Belfry clock disc overlaps louver window and entry porch roof is flat vs gable porch; separate dial/louver and gable the porch.
footprintProblem: none
Two-storey clapboard hall, hip roof, NE tower with pyramidal roof and high brick foundation match dimensions/photo.
North doubled/triple windows, south rhythm, east stepped stair windows and basement doors are specific and regular.
Broad dormers, tablet, Ionic porch columns, granite steps and chimneys are present.
Footprint matches 80x46 ft; silhouette detail at belfry/porch is the only notable simplification.
