---
nrhp_ref: '95000462'
name: Robins, Will M., House
state: new-mexico
county: sierra
city: Hillsboro
address: Jct. of Main St. and Fifth Ave., SW corner
gers_id: 17e3d387-c4bf-43c1-a2ed-595e768ea004
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.57218905
lat: 32.9194068
eave_height_m: 3.7
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000462
sculpt: sculpt.py
anchor:
  lon: -107.57218905
  lat: 32.9194068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002085a1c49de45ac055dd239bab75404038c4d3869ee45ac09e2e41fcb27540406deb02b99fe45ac0feda55a3b275404055acd0f69ee45ac0b4893842ab7540402085a1c49de45ac055dd239bab754040
  bbox:
  - -107.5722487
  - 32.9192889
  - -107.5721294
  - 32.9195247
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000462 — Robins, Will M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story Late Victorian Vernacular adobe, front + intersecting side gable corrugated metal roof, faces north Main St SW corner Fifth Ave, square bay on main facade with windows all three sides + colored-glass rim, attic vent with peaked lintel in front gable, raised wraparound porch with lower front-gable roof, posts/brackets/railing/frieze, second east porch with five doors, 1/1 windows, five chimneys. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `17e3d387-c4bf-43c1-a2ed-595e768ea004` v4, score 39.3, dist 0.7 m,
area 172.9 m², name None, evidence ['dist 0.7m'].
Score39.3 dist0.7; long 25.3x6.9m footprint matches long narrow lot/house. Provisional: adjacent irregular footprint west may include porch/bay.
Anchor = footprint ring vertex-mean (-107.57218905, 32.9194068), never the NRHP point
(-107.57223828899998, 32.91942801000005).
Footprint problem: narrow ML footprint; bay/porch not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.28×6.92 m plan on footprint axes
   (u at -80.1°, front at +u), gable_u roof, eave 3.7 m / total 5.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: front bay, porch roof/posts/rail, five chimneys.

Heights: Eave 3.7/total 5.9m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Wraparound porch at full scale (front+both sides: deck, posts, railing, frieze, lower front-gable porch roof) and square bay with windows on three sides + colored-glass rim band replace small end porch; intersecting gables, five chimneys kept, white walls.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Square bay windows enlarged on all three faces; wraparound porch drawn in toward the too-small footprint with solid top rails and brackets; attic vent with peaked lintel added in the front gable; roof lightened to corrugated metal so it no longer dominates; white porch trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
