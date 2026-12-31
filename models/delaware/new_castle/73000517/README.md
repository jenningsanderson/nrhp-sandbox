---
nrhp_ref: '73000517'
name: Naudain, Arnold S., House
state: delaware
county: new_castle
city: Middletown
address: S of Middletown on DE 71
gers_id: 4769b48b-9442-41bc-9650-fcead1bbc7a5
overture_version: 2
status: finished
lon: -75.70347473333334
lat: 39.420923244444445
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000517
anchor:
  lon: -75.70347473333334
  lat: 39.420923244444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008613e2db05ed52c0bbc9b95ee4b54340a354675a07ed52c044f57b07e4b54340261f16c506ed52c035745886ddb5434003d9a15005ed52c0e2d121cbddb5434045b1266005ed52c0c9ffe4efdeb543400f2b37ac04ed52c0c9ffe4efdeb54340695c93c904ed52c0879455c7e0b543405017299405ed52c07b2e5393e0b543408613e2db05ed52c0bbc9b95ee4b54340
  bbox:
  - -75.7035738
  - 39.4208229
  - -75.7034102
  - 39.4210318
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 73000517 — Naudain, Arnold S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 viewed (west front). Quoted: 'five-bay, 2 1/2-story center block'; 'To the south is a two-story wing'; 'belt course appears only on the front, or west, wall'; 'square-paned transom light surmounts the door which marks the center bay'; 'hipped roof ... pierced only by the two chimneys'; 'covered with ashlar-scored stucco ... Flemish bond brickwork of the west wall'. Photo: stuccoed brick, white sash, lower south wing with own chimney.

Identity confidence: confident — exact/near-exact Overture name "Arnold S. Naudain House", top candidate score 105.9, dist 0.0 m, area 197.7 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.64 'Arnold S. Naudain House'"], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Match decision: accept top candidate (score >= 34); no reassignment. NRHP point [-75.70355229999996, 39.420944088000056] (never the anchor). Anchor = footprint ring vertex-mean (-75.70347473333334, 39.420923244444445), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Main 5-bay 2.5-storey stucco/brick block with hipped roof and 2 chimneys, lower 2-storey south wing, small rear protrusion; former east wing and Victorian porch absent per text, not modelled.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands, chimneys/dormers/porches as documented.

Heights: eave 6.4 m, total 9.4 m. Main eave 6.4/hip ridge 9.2 m, chimneys 9.7, from 2.5-storey photo; Overture height 5.19 m below eave, not used.
Uncertainties: unseen elevations follow documented bay rhythm; footprint_problem=none — merged/oversize footprint portions are modelled as lower inferred wings/extensions and flagged, not asserted as nomination fabric. Status held pending independent judge.

## Judge reviews

# Judge review — 73000517 (tranche NJ6, separate critical judge)

Final scores: 3.5/4.0/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: South wing is as deep/long as main block and rear shed protrusion is undocumented, flattening main-vs-wing hierarchy.
footprintProblem: none

Identity confidence: Confident: point-in-footprint, Overture name 'Arnold S. Naudain House', score 105.9.

Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: 5-bay 2.5-storey hipped main block with lower 2-storey south wing matches photo/text; wing proportions heavy. Openings: regular 5 bays, centre door, wing 2 bays with offset door match photo rhythm. Features: front belt course, two main chimneys plus wing chimney; transom not distinct. Materials: ashlar-scored stucco tan-grey with pale sash. Footprint: clean single footprint, no merged flag warranted.
Evidence: README.md + sculpt.py read; cached nomination Text/Photos in cache-NC7 viewed; candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ6/73000517.png and viewed. Pass bar mean >=3.5, no category <3, footprint >=3.
