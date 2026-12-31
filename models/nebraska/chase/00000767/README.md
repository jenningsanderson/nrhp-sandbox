---
nrhp_ref: '00000767'
name: Balcony House
state: nebraska
county: chase
city: Imperial
address: 1006 Court St.
gers_id: 1ec40794-9a91-474e-b6e2-d34819777724
overture_version: 2
status: finished
held_reason: null
lon: -101.64496833
lat: 40.52008603
eave_height_m: 6.5
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000767
sculpt: sculpt.py
anchor:
  lon: -101.64496833
  lat: 40.52008603
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dcc3149b456959c04572e8e39042444059411da0456959c0f624558094424440643f8ba5486959c090e91a7794424440b121eea0486959c01b4f5f2a914244403bf4273b476959c0030d912e914244407094bc3a476959c0c8f4dfde90424440dcc3149b456959c04572e8e390424440
  bbox:
  - -101.645059
  - 40.5200461
  - -101.6448734
  - 40.5201569
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000767 — Balcony House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Eclectic two-story frame building: 1880s rural school moved 1921, two-story east addition, glassed-in second-floor balconies completely surrounding historic school sheltering grade-level concrete porch; gabled asphalt-shingle roof, wood walls, concrete foundation; original 2/2 double-hung windows first floor, original school doors/vestibule on south facade. Photos 1-3 viewed: east gable main facade with full-width porch columns + continuous upper glass balcony band + sign, long south side likewise, plainer rear/north side.

## Match decision

Chosen GERS `1ec40794-9a91-474e-b6e2-d34819777724` v2, score 90.0, dist 0.0 m,
area 183.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 183.7m2, 15.7x12.2m; margin 63.2. Outline notch at SW is porch/balcony edge.
Anchor = footprint ring vertex-mean (-101.64496833, 40.52008603), never the NRHP point
(-101.64500465599997, 40.52013795000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   model rect u -7.8..7.8, v -6.0..6.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Palette wall [0.93, 0.91, 0.86, 1], roof [0.42, 0.4, 0.38, 1], accent [0.25, 0.27, 0.3, 1], texture clapboard.
Heights eave 6.5 m / total 9.1 m. Eave 6.5m/total 9.1m from two-story form/photo; Overture height 6.07m approx eave.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 00000767 Balcony House

Scores: 3.5/3.5/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: The defining glassed-in second-floor balcony completely surrounding the school and sheltering the grade-level porch reads as ordinary dark windows in a solid wall behind columns, with no recessed porch/balcony depth or continuous glass band.
footprintProblem: none

Independent judge (did not sculpt). Evidence: nomination Section 7 and Photos 1-3 in cache-ne1-2; render of candidate.gltf.

Critique: Massing/roof 3.5 — two-story frame block with gabled asphalt roof and east/south porch columns matches the general form, though the moved school plus east addition distinction is not legible. Openings/bays 3.5 — dense regular upper window rhythm on east/south, plainer north/west and first-floor 2/2-type windows/doors follow photos/text. Features 3 — columns, balcony/porch bands, concrete porch slabs, steps and sign slab present; balcony enclosure, vestibule and sign lettering are simplified/absent. Materials/color 4 — white wood/clapboard, dark shingle roof and concrete foundation fit. Footprint fit 4 — score 90 point-in-footprint, 183.7 m2 / 15.7x12.2 m; the SW porch/balcony notch is squared off in the model rectangle.

Regression/detail check: Upper windows are regular, matching the continuous balcony rhythm rather than irregular invention; no dormers/chimneys/statue added. Next iteration should recess/glaze the balcony band and porch instead of adding ornament.
