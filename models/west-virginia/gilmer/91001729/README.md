---
nrhp_ref: '91001729'
name: Arbuckle, John E., House
state: west-virginia
county: gilmer
city: Glenville
address: 213 Court St.
gers_id: 8f8b66a0-0bbc-4b9b-8c88-5d70b1caaa99
overture_version: 1
status: finished
held_reason: null
lon: -80.83527876000001
lat: 38.93514806
eave_height_m: 7.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001729
anchor:
  lon: -80.83527876000001
  lat: 38.93514806
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000007786a92d753554c0af038cd3b577434093516518773554c0e01dcf1db377434005b4be92753554c0ac2aea82b0774340ee186888743554c0b72e90fbb1774340e9e802a8733554c07b10a738b37743407786a92d753554c0af038cd3b5774340
  bbox:
  - -80.835394
  - 38.9350742
  - -80.8351841
  - 38.9352364
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001729 — Arbuckle, John E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

1910 Queen Anne 2.5 story, cut sandstone foundation, common-bond brick veneer, asphalt (orig slate) hipped roof, octagonal tower SE corner high pitched roof+weathervane, fish-scale shingles attic, stone sills/lintels, symmetrical SE facade centre entrance sidelights+transom, arched door/window above to porch roof, 2-story segmental bay opposite tower, gabled dormer Palladian+fish-scale, wrap porch Ionic columns groups of three at entrance, SW segmental bay+dormer, dentiled cornice. Photo viewed front.

## Match decision

Top score 110 point-in-footprint name 'Arbuckle House', 162.6 m2, 13.7x12.0 m frame. Accepted high confidence.
Anchor = footprint ring vertex-mean (-80.83527876000001, 38.93514806),
never the NRHP point [-80.83525679099995, 38.93517076300003]. Footprint 162.6 m2,
dist 0.0 m, score 110.0, sources ['OpenStreetMap'],
name 'Arbuckle House'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 12.6 m. Eave 7.4/total 12.6 (tower spire) from 2.5 stories+photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.
