---
nrhp_ref: '75000171'
name: Stafford Cabin
state: arizona
county: cochise
city: Willcox
address: 30 mi. SE of Willcox in Chiricahua National Monument
gers_id: 284755b3-9e4d-4578-80d1-32e9208993e2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.36861849
lat: 32.00872593
eave_height_m: 2.9
total_height_m: 4.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000171
sculpt: sculpt.py
anchor:
  lon: -109.36861849
  lat: 32.00872593
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007da0cb8a97575bc0269b61591f01404082d0306b98575bc04fbeea121f014040e2653c0098575bc06926ce401b014040b9ecc67196575bc09e67a2be1b0140406b6688be96575bc0144a157b1e0140408faf986c97575bc04aa58e441e0140407da0cb8a97575bc0269b61591f014040
  bbox:
  - -109.3686779
  - 32.0086442
  - -109.3685574
  - 32.0087692
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000171 — Stafford Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Log cabin chinked with adobe, stone fireplace/chimney at south end, asphalt-shingle gable roof, lean-to addition, front porch with cement floor extending length of log portion. Photos 1-2 viewed.

## Match decision

Chosen GERS `284755b3-9e4d-4578-80d1-32e9208993e2` v2, score 25.0, dist 57.1 m,
area 104.7 m², name 'Stafford Cabin', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named exact 'Stafford Cabin', area 104.7m2, 57.1m from NRHP point (rural point offset); nearest other 267m. Identity flag: name-based.
Anchor = footprint ring vertex-mean (-109.36861849, 32.00872593), never the NRHP point
(-109.36922894799994, 32.00897348600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 13.1×9.1 m on footprint axes
   (u at -79.4°, offset (1.7,-0.2) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): main roof pitch/overhang lowered (total 4.15m) so log cabin, lean-to and full-length porch read at cabin scale; east gable-end windows added on modelled wall. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 2.9 m / total 4.15 m from nomination form and photo proportion.
Wall [0.48, 0.36, 0.26, 1], roof [0.38, 0.34, 0.3, 1], accent [0.62, 0.58, 0.52, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 75000171 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: roof is an oversized steep slab swallowing the low log cabin, lean-to and porch proportions in photos
footprintProblem: none

## Critique
Log/adobe palette, stone end chimney, front porch full length, lean-to and gable roof are all present; named footprint is plausible despite 57.1m point offset. Openings are sparse and log chinking reads only via texture, porch posts/roof merge into main roof.

## Regression/detail check
Chimney and porch are documented; no dormers/signage invented. Detail issue is roof overhang/pitch regularity versus low cabin silhouette.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: main roof is still an oversized dark slab swallowing the low log cabin, lean-to and porch proportions
footprintProblem: none

### Critique
Lowered pitch/overhang (total 4.15m), stone end chimney, full-length front porch, lean-to and added gable-end windows improve cabin scale. Log/adobe walls render pale with chinking only via texture, porch posts/roof merge into the main roof, and openings remain sparse; name-based identity held (57.1m offset).

### Regression/detail check
Roof lowering is not a regression and adds no unevidenced complexity; windows regular, stone chimney silhouette correct, no signage issue.
