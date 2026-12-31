---
nrhp_ref: '04000441'
name: Goodine, Alice Lord, House
state: vermont
county: Caledonia
city: Groton
address: 276 Scott Highway
gers_id: f5801257-b3df-4713-8600-795c35280c5a
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
  Colonial Revival ell porch with columns/balustrade/east return, glazed three-sided bay, storefront door+plate
  glass+railed porch above, barn doors/hay-loft replacing uniform windows, invented chimney removed, white
  siding. Remaining: main/ell/barn roof planes intersect as steep hip-like slabs, barn and rear walls
  largely blank, sash sparse and beige, identity still reassigned-assumptive so footprint fit cannot pass.'
lon: -72.1938721875
lat: 44.2103558375
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000441
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
    Colonial Revival ell porch with columns/balustrade/east return, glazed three-sided bay, storefront
    door+plate glass+railed porch above, barn doors/hay-loft replacing uniform windows, invented chimney
    removed, white siding. Remaining: main/ell/barn roof planes intersect as steep hip-like slabs, barn
    and rear walls largely blank, sash sparse and beige, identity still reassigned-assumptive so footprint
    fit cannot pass.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'complex: footprint merges main block, ell and attached barn; all three modelled, detached
  shed not in footprint/not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.1938721875
  lat: 44.2103558375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cb2bd7db660c52c0fd0978e3ee1a46406543ed6d690c52c0f06f2b18f01a464082fdd7b9690c52c056b19d94ee1a4640354c231c690c52c0628d695cee1a4640b8109a136a0c52c0be5aa43fea1a46402a487da3670c52c0953d53f9e81a464013094be1660c52c04c3d66fbeb1a464060baff7e670c52c0f8c84164ec1a4640cb2bd7db660c52c0fd0978e3ee1a4640
  bbox:
  - -72.1939744
  - 44.2102348
  - -72.193778
  - 44.2104521
publishable: false
---

# 04000441 — Goodine, Alice Lord, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story gable-roofed wood-frame house: main 5x3-bay c.1840 Greek Revival block, c.1877 4x3-bay Queen Anne ell to east, c.1877 2-story gable-front barn at NW corner (Section 7).
- White asphalt-shingle siding over clapboard, standing-seam metal gable roofs, granite foundation; c.1920 1-story storefront addition on south gable end with porch above.
- Colonial Revival porch wraps ell; large bay window east of porch; 2/2 sash; one surviving ridge chimney on main block. Photos 1,3 show street front, ell porch and barn.

## Match decision

reassigned-assumptive: named 'Groton Free Public Library' candidate 63044b32 (7.0m) rejected as the library building; chosen unnamed f5801257 (8.9m) L-plan matches main block + ell + barn complex at 276 Scott Hwy. Chosen f5801257-b3df-4713-8600-795c35280c5a score 31.1, dist 8.9m,
area 244.7m2, Overture height 10.6, name None,
evidence ['dist 8.9m']. Anchor = footprint ring vertex-mean
(-72.1938721875, 44.2103558375), never the NRHP point [-72.19406011699994, 44.210340710000025].
Footprint problem: complex: footprint merges main block, ell and attached barn; all three modelled, detached shed not in footprint/not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.4m main block from 2 stories + photos; Overture height 10.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.8 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
Ell porch is a single flat slab on three columns, not the Colonial Revival porch wrapping the ell in photo 3; the large east bay window is a blank box with no glazing, the c.1920 storefront addition has no entrance door or porch above it, barn walls get uniform house windows and are largely blank, and an extra ell chimney is invented (one surviving main-block chimney documented). Walls render beige, not white asphalt-shingle siding. Identity: reassigned-assumptive: named 'Groton Free Public Library' candidate 63044b32 (7.0m) rejected as the library building; chosen unnamed f5801257 (8.9m) L-plan matches main block + ell + barn complex at 276 Scott Hwy. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Ell porch rebuilt as a Colonial Revival porch with deck, five columns with collars, entablature, shed roof, balustrade and an east return wrapping the ell corner; east bay window rebuilt three-sided and fully glazed; c.1920 storefront given a centred entrance door, plate glass and a railed porch above it on posts; barn stripped of uniform house windows in favour of large sliding barn doors, a hay-loft door and sparse small square windows; invented ell chimney removed (one surviving main-block chimney, dark masonry); walls whitened to the documented white asphalt-shingle siding with wall colour written as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
