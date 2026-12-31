---
nrhp_ref: 76000196
name: Fiske, Catherine, Seminary For Young Ladies
state: new-hampshire
county: cheshire
city: Keene
address: 251 Main St.
gers_id: aadc93cb-495b-48f3-8963-ad84827fa7bc
overture_version: 2
status: finished
lon: -72.27786174285714
lat: 42.92735771428571
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000196
sculpt: sculpt.py
anchor:
  lon: -72.27786174285714
  lat: 42.92735771428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000ced83cb3c91152c0af319ef7b57645408623a35ecb1152c09d989aa9b57645408cb564faca1152c0eda3ae10b1764540c2137afdc91152c0e7ccd13eb1764540a4e3c51dca1152c0b00ffcb9b27645409ff87b73c91152c033c005d9b27645406f5dd669c91152c0f8794265b2764540348ddc89c81152c075255d8eb2764540a5bbeb6cc81152c09f48e647b2764540db166536c81152c06f682508b27645400b28d4d3c71152c09fecc1ffb1764540a0a28f9ec71152c08dddf41db2764540bed2437ec71152c057827b54b2764540e11ef065c71152c0040e57bdb2764540827577f8c61152c0f80379d1b2764540a69311bcc61152c087be60dcb2764540111956f1c61152c080c7a64bb5764540fff27ffdc61152c0560042dab57645408ead6708c71152c02001ed58b6764540b85a272ec71152c01924d813b8764540394778d6c91152c00d62b197b7764540ced83cb3c91152c0af319ef7b5764540
  bbox:
  - -72.2780377
  - 42.9272786
  - -72.2777548
  - 42.9274926
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 76000196 — Fiske, Catherine, Seminary For Young Ladies

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1805 foursquare 2-story white-painted brick mansion, hip roof, Federal brick lintels/keystones, Italianate bracketed cornice/hooded 2nd-floor pediments, square open entrance porch triple posts, arched fan+sidelights, rear ell+garage shed, 6 fireplaces. Photo viewed: curved south bay, shuttered sash, porch.

## Match decision

REASSIGNED confident identity: rejected top 46ae5e8a 'Allstate' east-side and 0f86ff5b Proctor House; chosen aadc93cb named 'Presidents House' 354.4m2 dist32.4m — nomination common name President's House, Keene State, 251 Main St. Outline includes rear ell + south bay arc.
Chosen GERS `aadc93cb-495b-48f3-8963-ad84827fa7bc` v2, score 7.6, dist 32.4 m,
area 354.4 m², name Presidents House, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-72.27786174285714, 42.92735771428571), never the NRHP point
(-72.27741068999995, 42.92718047300008).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.
5. Stage-5 fix (judge 3/3/3/4/3, HELD): rear ell shrunk from 7.5x11m hip block rivalling mansion to subordinate 5.8x8m gabled ell (eave 3.9m) with separate low garage shed west; curved south bay given grouped windows both floors; Italianate hoods over 2nd-floor front sash and keystoned lintels below added.

Heights eave 7.2 m / total 9.8 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

## Judge reviews

# Judge review — 76000196 Fiske, Catherine, Seminary For Young Ladies
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Shrink/rework the rear ell-garage: modelled as a large second hip-roofed block rivalling the mansion.
footprintProblem: complex
Two-storey white-painted brick foursquare with hip roof, five-bay front, arched fan entrance, triple-post porch, bracketed cornice and curved south bay are recognisable.
Rear ell plus garage shed is inflated into a 7.5x11 m hip block; bay has a conical cap and no clear bay windows, distorting the outline/photo massing.
Italianate hooded second-floor pediments and Federal keystoned lintels are absent; side/rear openings are generic rhythm.
Named Presidents House footprint identity is convincing and model roughly fills it, but internal allocation is too crude to pass.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Curved south bay still carries a conical cap and hoods/lintels are plain slabs without pediment/keystone shaping.
footprintProblem: complex
Rear ell is now subordinate gabled mass with a separate low garage shed, bay windows are grouped on both floors, and front hoods/lintels are present; no regularity regression vs stage 3.
Improvement from prior 3.20 to PASS, with complex-footprint internal allocation still only adequate (FP 3).
