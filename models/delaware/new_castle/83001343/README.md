---
nrhp_ref: '83001343'
name: Head of Christiana United Presbyterian Church
state: delaware
county: new_castle
city: Newark
address: 1100 Church Rd.
gers_id: d50a1149-4452-41a6-b6b7-63821a1e7a26
overture_version: 2
status: finished
lon: -75.786358225
lat: 39.6919012875
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001343
anchor:
  lon: -75.786358225
  lat: 39.6919012875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000028277f9c55f252c0bdf039668fd84340daff006b55f252c00cb4965d8bd843402af16f8651f252c089bbd5ce8bd843400cd8c4b851f252c0992ec4ea8fd84340dcf4673f52f252c022b6aadb8fd8434059ce948c52f252c03c139a2496d843409f43746355f252c042bc64d295d843408daa701555f252c0346953758fd8434028277f9c55f252c0bdf039668fd84340
  bbox:
  - -75.7864753
  - 39.6917531
  - -75.7862259
  - 39.692082
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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
---

# 83001343 — Head of Christiana United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Top candidate chosen: name "Head of Christiana Presbyterian Church" (name-sim 0.92), score 58.4, dist 4.5 m, area 606.1 m2. Footprint merges church (north arm) + hyphen + modern rear building (south block). Identity confident.
Chosen GERS d50a1149-4452-41a6-b6b7-63821a1e7a26 v2, score 58.4, dist 4.5 m,
area 606.1 m2, Overture height 5.744601726531982, name 'Head of Christiana Presbyterian Church',
evidence ['dist 4.5m', "name-sim 0.92 'Head of Christiana Presbyterian Church'"]. NRHP point [-75.78641303399996, 39.69211557300008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.786358225, 39.6919012875), unverified.

## Evidence

Text: "one story, four bay, gable-roofed brick structure dating from 1859...modern brick two-and-a-half story building to the rear linked by a connecting hyphen...seven course common bond over stuccoed stone foundation...four bays by two bays, two openings on the north facade bricked in and partially covered by a modern vestibule...four elongated windows on each side, stained glass...molded box cornice with full gable end returns and scroll modillions...rectangular, gable front plan with pedimented gables and oblong windows". Photo p.1 view from northeast (gable front + vestibule + side windows + modern rear building + cemetery) viewed.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: 1859 brick gable-front church on the north arm of the footprint: pedimented north gable with attic window, modern pedimented vestibule, four elongated stained-glass windows per side, box cornice with returns, side chimney; modern 2.5-story brick rear building + hyphen modelled as secondary massing filling the south footprint block.

Heights: eave 6.8 m, total 11.0 m. Church eave 6.8/ridge 11.0 m (tall one-story nave, Photo p.1); annex eave 7.6/ridge 10.2 m. Overture height 5.74 m below church eave, not used.

## Uncertainties / footprint problems

Merged footprint: church/annex split at the hyphen is inferred from footprint notch + Photo p.1; vestibule kept inside footprint north edge (church shortened accordingly). Anchor unverified. Cemetery/stuccoed stone wall not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001343 Head of Christiana United Presbyterian Church
Final scores: 3.5/3.5/3.5/4/3 = 3.5
Verdict: PASS
Largest discrepancy: Modern rear building is given a wide hip roof dominating the merged footprint, where the photo shows a gabled annex; church/annex split at the hyphen is inferred.
footprintProblem: merged

Justification: Massing/roof 3.5 — tall one-story gable-front 1859 church with pedimented north gable, modern vestibule, hyphen and 2.5-story rear building in the right sequence; annex roof form and church shortened to keep the vestibule inside the footprint. Openings/bays 3.5 — four regular elongated side windows per side, bricked-in north openings flanking the vestibule, offset vestibule door, gable attic window with shutters. Features 3.5 — box cornice, side brackets/modillions, brick pilasters between side bays, tall side chimney and stuccoed stone foundation present; full gable-end returns and vestibule cross not distinct. Materials/color 4 — brick palette WALL [0.5,0.3,0.24] brick texture (avg RGB 123,74,59), blue-grey accent reads as stained glass; beige flat render is the renderer's no-baseColorFactor default. Footprint fit 3 — model fills the merged church+hyphen+annex footprint, split inferred from the footprint notch, anchor unverified.
Identity: Confident — near-exact-name footprint; gable-front church, vestibule, side chimney and cemetery-side form match the photo. Historic church is the north arm only.
