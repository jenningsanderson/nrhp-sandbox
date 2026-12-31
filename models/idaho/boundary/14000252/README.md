---
nrhp_ref: '14000252'
name: U.S. Inspection Station--Porthill, Idaho
state: idaho
county: boundary
city: Porthill
address: ID 1
gers_id: 26c6bebe-4c4c-4791-b40f-6d73331fea4d
overture_version: 1
status: finished
held_reason: null
lon: -116.498425975
lat: 48.999730233
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000252
sculpt: sculpt.py
anchor:
  lon: -116.498425975
  lat: 48.999730233
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ae5ae37de61f5dc0b23f9afbf57f484078ba4e7ee61f5dc083932353f47f4840a9a04731e51f5dc0eed34c52f47f4840de40dc30e51f5dc0a635bc0ff67f484044c4cda9e41f5dc0a635bc0ff67f4840796462a9e41f5dc05dab98a5f87f4840e9ff6673e61f5dc05dab98a5f87f484013ad2699e61f5dc063c4f473f97f4840d175e107e71f5dc063c4f473f97f4840d175e107e71f5dc00a7f2b7ef87f4840546b065de71f5dc00a7f2b7ef87f4840e92add5de71f5dc047ff70fcf57f4840ae5ae37de61f5dc0b23f9afbf57f4840
  bbox:
  - -116.4984965
  - 48.9996436
  - -116.4983314
  - 48.9998002
publishable: true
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
footprint_problem: none
---

# 14000252 — U.S. Inspection Station--Porthill, Idaho

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive match score29.4 but footprint projections match nomination; garage not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1938 Colonial Revival 1.5-story 3-bay running-bond brick inspection station facing south, concrete foundation, side-gable wood-shingle roof, center projecting entry hipped roof extended porte-cochere paired square wood columns concrete bases, 12-pane door 4-unit sidelights, 6/6 windows concrete sills, lunette attic vents gable ends, central north brick chimney, NW covered basement entry, contributing garage NW not modelled. Photos PDF not digitized; Text photo pages viewed (garage/interior only).

## Match decision

Corrected rematch score29.4 dist10.6m area145.4m2; footprint shape matches nomination exactly (south porte-cochere projection + NW basement-entry projection), identity defensible despite score<34, assumptive flagged. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `26c6bebe-4c4c-4791-b40f-6d73331fea4d` v1, corrected score 29.4, dist 10.6 m,
area 145.4 m², sources OpenStreetMap, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.498425975, 48.999730233), never the NRHP point
(-116.49840813699996, 48.99954772700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.1×17.3 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.2 m / total 8.2 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Judge reviews

# Judge review — 14000252 U.S. Inspection Station--Porthill, Idaho

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Assumptive match (dist 10.6 m, score 29.4) and contributing garage omitted; gable-end stacked windows overstate attic openings
footprintProblem: none

Nearest candidate, footprint projections match nomination, identity probable. Symmetrical 3-bay brick, side-gable shingle roof, projecting center entry with hipped porte-cochere on paired columns, lunette gable vents, north chimney and basement entry all present vs Section 7 (no exterior photo digitized). 6/6 rhythm simplified but regular.
