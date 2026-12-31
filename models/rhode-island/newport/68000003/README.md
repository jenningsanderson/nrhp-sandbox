---
nrhp_ref: '68000003'
name: Hunter House
state: rhode-island
county: Newport
city: Newport
address: 54 Washington St.
gers_id: 1ed1e28c-2c5a-47f7-9e18-c3ffbc66d8e4
overture_version: 3
status: finished
lon: -71.3210037
lat: 41.4925268
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000003
sculpt: sculpt.py
anchor:
  lon: -71.3210037
  lat: 41.4925268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9b23d1f8ad451c029965b5a0dbf4440dcfbafce8cd451c0b8c60cf90cbf4440a6fff6868cd451c025d126e208bf4440b4b684d789d451c096a0754309bf4440e9b23d1f8ad451c029965b5a0dbf4440
  bbox:
  - -71.3210942
  - 41.4924586
  - -71.3209132
  - 41.492595
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000003 — Hunter House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'large two-and-one-half story frame and clapboard structure with a balustraded gambrel roof'; symmetrical rectangular windows front (land/east) and ends; round-headed stair window; 'Two dormers light the attic of the west side'; segmented pediment door. Photos: east front 5 bays, centre door, gambrel ends with attic windows, roof balustrade, chimneys.

## Match decision

confident score 82.8 dist 12.2 m name-exact 'Hunter House', polygon-overlap 1.00, area 188.0 m2; nearer 53.8 m2 candidate rejected as outbuilding-scale.
Chosen GERS 1ed1e28c-2c5a-47f7-9e18-c3ffbc66d8e4 (Overture version 3, release 2026-12-16.0),
score 82.8, dist 12.2 m, area 188.0 m2,
evidence ['dist 12.2m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Hunter House'"], Overture name 'Hunter House'.
Anchor = footprint ring vertex-mean (-71.32100370, 41.49252680), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 7.6 m, total 10.8 m — 2.5-story frame house, gambrel roof; Overture h6.4 low.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 68000003 Hunter House (Newport tranche N3, independent judge)

Final scores: 3.5/3.5/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Gambrel end planes show pale patch/shard areas and west stair window overlaps its neighbour; windows taller/narrower than photo.
footprintProblem: none

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/68000003-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident: name-exact, 188 m2, polygon-overlap 1.00. Candidate hash = rounds/stage-3.gltf (md5 dbc1f598...).
Massing/roof 3.5: 2.5-storey block, balustraded gambrel roof, two chimneys; gambrel end geometry has pale patch planes that read as shards from az0/180.
Openings/bays 3.5: east front 5 bays with centre door matches photo; two west dormers per nomination; west middle windows overlap/irregular (stair window), end walls 2 bays.
Features 3.5: roof balustrade, dormers, door pediment slab (segmented pediment simplified), round-headed stair window not clearly legible.
Materials 3.5: pale clapboard/trim, grey roof explicit; wall tone slightly tan vs photo's light siding.
Footprint fit 4.5: model plan matches footprint closely.
Passes; gambrel patch planes are the first fix if iterated.
