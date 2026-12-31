---
nrhp_ref: '78000228'
name: Elkins Tavern
state: vermont
county: Caledonia
city: Peacham
address: Bailey-Hazen Rd.
gers_id: 5b0a7566-90ff-45ee-8bf7-0a144971360f
status: finished
held_reason: null
lon: -72.15641675
lat: 44.321691799999996
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000228
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: none for chosen footprint; rear ell/porch modelled as projections beyond rectangle
sculpt: sculpt.py
anchor:
  lon: -72.15641675
  lat: 44.321691799999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fae06bbe000a52c06c5ed5592d294640c320faff020a52c04149810530294640fe0461b8040a52c0c505fb0a2d29464034c5d276020a52c0f01a4f5f2a294640fae06bbe000a52c06c5ed5592d294640
  bbox:
  - -72.1565381
  - 44.3216056
  - -72.1562954
  - 44.321778
publishable: true
---

# 78000228 — Elkins Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 3-story clapboard post-and-beam tavern (1787), gabled roof, low stone foundation, main rectangle five bays wide x two deep (nomination description).
- West facade central Georgian doorway: full entablature on fluted pilasters, gable pediment, multi-panel door with multi-pane transom; windows cornice-capped with green louvered shutters, graduated by story.
- North central Federal entry; south 1-story porch; rear 1-story ell + wagon shed; barn across street separate. Photos show five-bay front.

## Match decision

reassigned within NRHP polygon: chosen 5b0a7566 class 'house' 14.3x13.1m; garage/shed polygon footprints rejected (barn across street). NRHP point is polygon centroid, 354.8m away. Chosen 5b0a7566-90ff-45ee-8bf7-0a144971360f score 30.0, dist 354.8m,
area 186.9m2, Overture height 5.8, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.15641675, 44.321691799999996), never the NRHP point [-72.1598125639034, 44.32385322160741].
Footprint problem: none for chosen footprint; rear ell/porch modelled as projections beyond rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m/ridge 12.0m from 3 stories; Overture height 5.8m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.2 (massing/roof 3.5,
openings/bays 3.0, features 3.0, materials/color
3.0, footprint fit 3.5). Largest discrepancy:
Five-bay front is present but windows render as solid green blocks (shutters swallowing the sash), the Georgian doorway's entablature/fluted pilasters/pediment is a pyramid porch on two columns, the south one-story porch is a floating slab, gable ends get a uniform 2x3 window grid against the photographed graduated openings, and chimneys are small green blocks, not the large brick stack in photo 1. Identity: reassigned within NRHP polygon: chosen 5b0a7566 class 'house' 14.3x13.1m; garage/shed polygon footprints rejected (barn across street). NRHP point is polygon centroid, 354.8m away. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Sash narrowed and rendered dark with green louvered shutters beside them (was solid green blocks swallowing the sash), graduated by story; Georgian doorway rebuilt with fluted pilasters, entablature, triangular pediment and transom (pyramid porch removed); south porch given deck, posts, balustrade and shed roof; gable ends graduated (two bays, small third-story windows) instead of a uniform 2x3 grid; north Federal entry and rear ell/wagon shed modelled; chimneys enlarged as dark masonry stacks; wall colour written as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
