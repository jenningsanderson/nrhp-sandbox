---
nrhp_ref: '95000461'
name: Bucher, William H., House
state: new-mexico
county: sierra
city: Hillsboro
address: 300 W. Main St.
gers_id: 35eed28e-9671-4f6e-a4a5-0c5f1fc78f2f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.57068523
lat: 32.91962298
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000461
sculpt: sculpt.py
anchor:
  lon: -107.57068523
  lat: 32.91962298
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000073e7d37487e45ac08302a557b97540400377459586e45ac087623c94b27540402722b2fe85e45ac05107c3cab2754040748e4b6686e45ac02077b6ecb5754040f2118cde84e45ac0f6af517bb67540401516815685e45ac0b99f9d1dba75404073e7d37487e45ac08302a557b9754040
  bbox:
  - -107.5707676
  - 32.9195123
  - -107.5706097
  - 32.9197423
publishable: false
footprint_problem: offset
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

# 95000461 — Bucher, William H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Irregular adobe house, front gable + double intersecting side gables, corrugated metal roofs, raised roofless porch with low concrete wall at main entrance, paneled door with sidelights/transom and pedimented lintel, simple wood casings/flat lintels, wide rectangle projecting east (by 1930), rear additions. Photos 1-3 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `35eed28e-9671-4f6e-a4a5-0c5f1fc78f2f` v4, score 20.0, dist 20.0 m,
area 189.9 m², name None, evidence ['dist 20.0m'].
REASSIGNED: nearest fragments (49/57m2) rejected as partial ML roofs; chosen 189.9m2 irregular footprint dist20m score20 at 300 W Main St, house-scale. Provisional.
Anchor = footprint ring vertex-mean (-107.57068523, 32.91962298), never the NRHP point
(-107.57042977899994, 32.91973573800004).
Footprint problem: fragmented ML footprints; provisional reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.59×14.98 m plan on footprint axes
   (u at 88.6°, front at +v), gable_v roof, eave 3.6 m / total 5.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: cross gable, porch wall/steps, chimney.

Heights: Eave 3.6/total 5.6m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Low hip block replaced by intersecting gables (front gable ridge 5.8 + side gable 5.4 + lower east projection 4.8); raised roofless porch with low concrete wall/steps, sidelight door with pedimented lintel; white adobe wall factor, dark sash.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Openings filled on front/rear/east faces as box openings with door transom and flat lintels; east projection demoted; raised porch deck and low concrete wall strengthened; white casing trim and corrugated roof factors explicit. Provisional footprint unchanged/flagged.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
