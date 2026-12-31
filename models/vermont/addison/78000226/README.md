---
nrhp_ref: '78000226'
name: New Haven Junction Depot
state: vermont
county: Addison
city: New Haven
address: North St.
gers_id: a5d00fb3-82c6-4cf1-8a59-f495f7e71d85
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Broad sloped canopies
  on bracket rows, lattice semaphore with blade/lamp and brick arched panelled openings fix the stage-3
  flat-slab/plain-box discrepancy; still held because brackets and five-bay arch rhythm read thin/generic
  at render scale and footprint includes the canopy zone at 16.6m vs documented 44ft.
lon: -73.18308415
lat: 44.123467399999996
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000226
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Broad sloped canopies
    on bracket rows, lattice semaphore with blade/lamp and brick arched panelled openings fix the stage-3
    flat-slab/plain-box discrepancy; still held because brackets and five-bay arch rhythm read thin/generic
    at render scale and footprint includes the canopy zone at 16.6m vs documented 44ft.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: none; footprint includes platform canopy zone
sculpt: sculpt.py
anchor:
  lon: -73.18308415
  lat: 44.123467399999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000208b23c5b64b52c0c5179238d00f464072b15879b84b52c09593f540d00f464013a91f8ab84b52c08007ab56cb0f4640d8c4b8d1b64b52c0b08b474ecb0f4640208b23c5b64b52c0c5179238d00f4640
  bbox:
  - -73.1831384
  - 44.1233919
  - -73.1830304
  - 44.1235429
publishable: false
---

# 78000226 — New Haven Junction Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- New Haven Junction Depot: 25x44ft rectangular brick railroad station, five bays, 1-2 stories, slate gable roof with broad overhang on chamfered triangular brackets (Sec.7).
- Panelled doors/windows, two interior end chimneys with corbelled cap on ridge, semaphore tower on west track side.
- One of two brick stations between Middlebury and Burlington.

## Match decision

assumptive-confident (nearest 8.3m, 16.6x8.4m vs documented 44x25ft; score 31.7 just below threshold). Chosen a5d00fb3-82c6-4cf1-8a59-f495f7e71d85 score 31.7, dist 8.3m,
area 139.4m2, Overture height 7.8, name None,
evidence ['dist 8.3m']. Anchor = footprint ring vertex-mean
(-73.18308415, 44.123467399999996), never the NRHP point [-73.18293005999993, 44.123394303000055].
Footprint problem: none; footprint includes platform canopy zone.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/ridge 8.4m; Overture height 7.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.5). Identity: assumptive-confident (nearest 8.3m, score 31.7).
Largest discrepancy: Platform canopy is a flat slab on plain posts, not broad overhang on chamfered triangular brackets; semaphore tower is a plain accent box, brick arched openings are generic rectangles and five-bay panelled doors/windows do not read.

Stage-5 changes, addressing that discrepancy first: Flat canopy slab replaced by broad sloped platform canopies on both track sides carried on rows of chamfered brackets; semaphore rebuilt as a lattice mast with blade arm and lamp; five-bay fronts given brick arched openings with trim arch bands and panelled doors with raised panels.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
