---
nrhp_ref: '95000464'
name: Webster, John M., House
state: new-mexico
county: sierra
city: Hillsboro
address: Jct. of Main St. and Fifth Ave., SE corner
gers_id: 30ef1178-0d2e-4bef-9f46-6ffd39b3bdcf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.57164862
lat: 32.91948473
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000464
sculpt: sculpt.py
anchor:
  lon: -107.57164862
  lat: 32.91948473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a6e62ed94e45ac0867071f9b4754040c438245a97e45ac0f16e1bfcb375404071b092ea96e45ac04238b066ae754040ead55b5e94e45ac01d007157af7540408a6e62ed94e45ac0867071f9b4754040
  bbox:
  - -107.5717378
  - 32.9193848
  - -107.5715557
  - 32.9195854
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000464 — Webster, John M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story Late Victorian Vernacular adobe, front-gable + two short side gables, shed-roof rear extension, faces north Main St SE corner Fifth Ave, one room wide at street on long narrow lot, metal roofs, 1/1 windows pedimented lintels, three-sided canted bay with four 1/1 windows on main facade, raised uncovered east porch with iron railing in L of east gable. Photos 1-2 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `30ef1178-0d2e-4bef-9f46-6ffd39b3bdcf` v1, score 34.3, dist 5.7 m,
area 274.4 m², name None, evidence ['dist 5.7m'].
Score34.3 dist5.7 at Main/Fifth SE corner.
Anchor = footprint ring vertex-mean (-107.57164862, 32.91948473), never the NRHP point
(-107.57170929099999, 32.91961923700006).
Footprint problem: rectangular ML footprint wider than one-room front; bay/porch not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.62×16.26 m plan on footprint axes
   (u at -87.3°, front at +v), gable_v roof, eave 3.7 m / total 5.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: canted bay, side gables, east porch deck/rail.

Heights: Eave 3.7/total 5.9m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Roof crater/triangulation deleted: narrow one-room-wide front-gable mass + side-gable wings + rear shed; canted bay with four windows and pedimented lintels; raised east porch with iron railing; white adobe, dark sash.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Canted bay enlarged with four box 1/1 windows on its faces; front mass narrowed to one-room-wide (7.2m) with pedimented lintels; side wings and rear shed demoted against the too-wide footprint; east porch iron railing given solid top rails/posts; white trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
