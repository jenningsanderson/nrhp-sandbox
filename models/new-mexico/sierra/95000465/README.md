---
nrhp_ref: '95000465'
name: Miller, George Tambling and Ninette Stocker, House
state: new-mexico
county: sierra
city: Hillsboro
address: Elenora St. S side, W of Union Church
gers_id: caa3f630-06b6-44c6-aee3-d4c512c35f83
overture_version: 4
status: finished
held_reason: null
lon: -107.56864097
lat: 32.91940578
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000465
sculpt: sculpt.py
anchor:
  lon: -107.56864097
  lat: 32.91940578
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fcb8478064e45ac0597446efaf754040f6ca619c64e45ac0abb420efb07540405bd2510e66e45ac09aed0a7db075404043ef439465e45ac0ef593222ac75404080b4a44863e45ac019bf3ad8ac7540409d8598a663e45ac0db526232b0754040fcb8478064e45ac0597446efaf754040
  bbox:
  - -107.568729
  - 32.9193156
  - -107.5685598
  - 32.9194621
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000465 — Miller, George Tambling and Ninette Stocker, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1894 one-story Late Victorian Vernacular black slag-block house, T-plan front + intersecting cross-gable metal roof, fish-scale shingle gable ends, decorative front window arrangement (large fixed pane, flanking casements, three fixed above, leaded beveled glass), 2/2 windows, east-facing entrance off open porch wrapping east side with chamfered posts/brackets, flat shingle porch roof, iron railing/steps, adobe kitchen + frame shed addition rear. Photos 1-2 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `caa3f630-06b6-44c6-aee3-d4c512c35f83` v4, score 90.0, dist 0.0 m,
area 179.8 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90 on Elenora St south side west of Union Church.
Anchor = footprint ring vertex-mean (-107.56864097, 32.91940578), never the NRHP point
(-107.56870986299998, 32.91941044200007).
Footprint problem: T-plan approximated by prism outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.49×14.62 m plan on footprint axes
   (u at -72.4°, front at +v), gable_v roof, eave 3.6 m / total 5.8 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: cross gable, east porch, rail, chimney.

Heights: Eave 3.6/total 5.8m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Beige hip block corrected to black slag-block walls (0.16) with pale coursing bands and trim fish-scale gable ends; T-plan cross gables; decorative leaded front window (large pane, flanking casements, three lights above); east wrap porch with posts/railing/flat roof.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.
