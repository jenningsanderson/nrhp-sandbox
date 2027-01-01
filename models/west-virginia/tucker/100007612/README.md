---
nrhp_ref: '100007612'
name: Buxton and Landstreet Company Store
state: west-virginia
county: tucker
city: Thomas
address: 571 Douglas Rd.
gers_id: d54c3d75-7292-44ae-a1fb-3ed102ccbf35
overture_version: 2
status: finished
held_reason: null
lon: -79.50695354999999
lat: 39.14210955
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007612.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007612.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007612
anchor:
  lon: -79.50695354999999
  lat: 39.14210955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000036e275b6ee053c03046240a2d9243400f8f0e596ee053c056ef703b34924340a67d737f75e053c0d36c7940349243409a5c8c8175e053c0adc32c0f2d924340036e275b6ee053c03046240a2d924340
  bbox:
  - -79.507172
  - 39.1419995
  - -79.5067351
  - 39.1422196
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 100007612 — Buxton and Landstreet Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

NOT DIGITIZED at NPS (placeholders). Substitute photos viewed (CoalCampUSA Dec 2005, cache-wv5): 1900 company store, 2-story, red brick long sides, tan/yellow brick front, flat roof parapet, front ground storefront glass bays, upper arched windows six each side of large central arch, stone basement/front terrace, side upper tall narrow windows 8 bays + small lower windows, plaques A.D. 1900 over doorway (lettering not modelled). Label substitute-source.

## Match decision

Top score 106.7 point-in-footprint name 'Buxton & Landstreet Gallery and Studios', 914.2 m2 rectangle 37.7x24.3 m. Accepted high confidence; evidence substitute.
Anchor = footprint ring vertex-mean (-79.50695354999999, 39.14210955),
never the NRHP point [-79.50690416099997, 39.14213296300005]. Footprint 914.2 m2,
dist 0.0 m, score 106.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Buxton & Landstreet Gallery and Studios'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.3 m. Eave 8.6/total 9.3 (parapet) from 2 tall stories+substitute photo; Overture height 7.89 close.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.
