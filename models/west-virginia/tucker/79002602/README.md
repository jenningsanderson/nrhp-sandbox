---
nrhp_ref: '79002602'
name: Cottrill Opera House
state: west-virginia
county: tucker
city: Thomas
address: East Ave.
gers_id: 1d74504f-19dc-4f03-abcd-0bdc6137e268
overture_version: 1
status: finished
held_reason: null
lon: -79.49777036
lat: 39.15047382
eave_height_m: 13.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002602
anchor:
  lon: -79.49777036
  lat: 39.15047382
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a1134207dddf53c08fb0034246934340e7d37487dedf53c0f02609d341934340fc500e0bdadf53c0b1b9b42b3e934340b590db8ad8df53c04f43af9a42934340969c6e34dbdf53c030ae02c644934340a1134207dddf53c08fb0034246934340
  bbox:
  - -79.4979571
  - 39.1503348
  - -79.4975917
  - 39.1505816
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002602 — Cottrill Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Cottrill Opera House: rectangular common-bond brick, high front impression 4-story 5-bay, auditorium+balcony inside; front NW only featured face, sides flat/arched openings, storefront windows north corner indented entrance, theatre entrance slightly south of centre, double doors south corner to stairs; circular brick panels 3rd floor projecting end bays, 3-course brick quoins corners, corbelled cornice under stuccoed upper front, three 2-story arched centre windows behind false coverings, orig high central panel + corner projections, name panels (lettering not modelled), marquee added. Photo viewed front: 3 tall arches, circular panels, stucco upper, storefront.

## Match decision

Top score 90 point-in-footprint, 451.0 m2, 26.7x17.2 m frame. Accepted.
Anchor = footprint ring vertex-mean (-79.49777036, 39.15047382),
never the NRHP point [-79.49775132999997, 39.15049615800007]. Footprint 451.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 13.2 m, total 15.0 m. Eave 13.2/total 15.0 (central front panel) from 4-story-impression front/photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Stuccoed upper front now pale stucco (trim material) above corbelled cornice - upper front wall, high central panel with cap, and corner projections/end bays above 11.8 m - keeping red brick below, restoring documented two-tone front. Name panel made dark accent with trim rails so it reads against stucco (no invented lettering). Roof flattened to a single thin 0.15 m low slab so it no longer reads pitched. Side/rear opening rhythm labelled inference in code.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
