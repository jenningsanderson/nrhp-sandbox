---
nrhp_ref: '90001856'
name: McClung, J. J., House
state: iowa
county: Decatur
city: Garden Grove
address: Jct. of Main and Vine Sts.
gers_id: f9618986-e977-4203-b280-5a5a629f99ed
status: finished
held_reason: null
footprint_problem: none
lon: -93.61030005
lat: 40.82726933
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001856
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 PASS mean 3.50 (prior stage-3 3.00); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.61030005
  lat: 40.82726933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 5
  footprint_wkb_hex: 010300000001000000090000008828cbb50d6757c0fb986ac1e6694440694b6771106757c013db38bde6694440aa0ce36e106757c0af21382ee369444039f878d70f6757c044e10e2fe36944406f980dd70f6757c0d4b59b85e269444010f230a30e6757c0fd344987e2694440a5b107a40e6757c050471163e36944409449b2b30d6757c07ac6be64e36944408828cbb50d6757c0fb986ac1e6694440
  bbox: [-93.6103786, 40.8272254, -93.6102113, 40.8273546]
publishable: true
---

# 90001856 - McClung, J. J., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge-fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **finished** (independent re-judge stage 5, see below) (stage-3 independent judge 2026-12-31 HELD, see JUDGE.md; stage-5 fix re-judged below). Nomination
Text+Photos PDFs digitized, downloaded sequentially paced to cache and
read/viewed; Mapillary not needed (photos sufficient).

## Evidence (nomination description read; photos viewed)

1908-09, 2.5-storey Colonial/Classical Revival, narrow clapboard on raised stone foundation, medium-pitch gable roof, full-height entry porch with paired fluted Corinthian columns, plain entablature and triangular pediment, second-storey porch, Palladian windows in gable ends, lunette in porch pediment, scalloped eave brackets. Photos: white clapboard, south front, central pedimented portico, flanking dormers, tall 1/1 sash.

## Match decision

Top candidate kept: 0.6 m from NRHP point, 180 m2, outline = main block plus south central porch projection; size/axis/address (Main/Vine corner) converge. **footprint_problem: none**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 3.00, see JUDGE.md.

## Palette / heights

Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set, texture clapboard), roof [0.32, 0.3, 0.3, 1],
accent [0.18, 0.22, 0.26, 1]. Eave 7.4 m, total 10.6 m
(documented size / photo proportion).

## Gaps

- Rear/east openings regularised; column fluting not modelled.
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 3.00 (massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem `none`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

South front narrowed to photo 3-bay composition (one tall sash each side of portico per floor, centre upper porch door, outer windows suppressed); portico pediment widened/flattened to true triangle with lunette (pyramid removed); dormers enlarged (1.7 m) with triangular pediment caps, symmetric about portico centre. Footprint_problem `none` retained. Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

PASS, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5); prior stage-3 mean 3.00; footprint_problem `none`; status `finished`, publishable true. Stage-5 fix verified in render+sculpt: south front is now the photo's three-bay composition (one tall sash each side of the portico per floor, centre door/upper porch door), portico pediment is a wide flat true triangle with lunette (pyramid gone), paired columns and second-storey porch retained, dormers enlarged with pediment caps symmetric about the portico centre. Largest remaining discrepancy: dormers carry a single window vs the photo's paired dormer windows, column fluting/capitals and scalloped brackets are simplified, and side/rear openings remain regularised grids. No silhouette feature added that is absent from the photos (chimneys only). Full critique/fixes in `JUDGE.md`.
