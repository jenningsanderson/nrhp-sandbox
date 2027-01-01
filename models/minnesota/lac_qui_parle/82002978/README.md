---
nrhp_ref: '82002978'
name: Commercial Bank Building
state: minnesota
county: lac_qui_parle
city: Dawson
address: Off US 212
gers_id: d42ddbdd-8d4c-4766-8243-a3cad18e2092
overture_version: 1
status: finished
held_reason: null
lon: -96.05431375
lat: 44.9293974
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002978
sculpt: sculpt.py
anchor:
  lon: -96.05431375
  lat: 44.9293974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e74fc01b770358c07b681f2bf8764640d8309e9c7c0358c0165bf745f8764640a8ac01a57c0358c04d94ced1f4764640b7cb2324770358c0b2a1f6b6f4764640e74fc01b770358c07b681f2bf8764640
  bbox:
  - -96.0544827
  - 44.9293431
  - -96.0541448
  - 44.9294517
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002978 — Commercial Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1892 two-story Richardsonian Romanesque brick bank, three-bay symmetrical street facade, brownstone/granite trim, ashlar foundation, central projecting bay with granite columns/colonettes, large plate-glass first-story windows with rusticated lintels, central semicircular arched multi-paned second-story window, dentils/modillions and crenellated parapet (photo). Front west short end, deep plan east.

## Match decision

Chosen GERS `d42ddbdd-8d4c-4766-8243-a3cad18e2092` v1, score 90.0, dist 0.0 m,
area 310.9 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 54.2; 12.0m front x 26.6m depth fits three-bay bank. Identity confident.
Anchor = footprint ring vertex-mean (-96.05431375, 44.92939740), never the NRHP point
(-96.05433728999998, 44.929420013000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6×12.0 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 7.6 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference: Side/rear openings inferred regular; parapet crenellation simplified; lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 82002978

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: central projecting bay is only columns/band, not a projecting mass; plate-glass/rusticated lintels and dentils weak
footprintProblem: none

Critique: Deep two-story block, west three-bay front, semicircular central upper window, crenellated parapet and dark brick read correctly vs photo. Side windows regular but invented in count; no signage lettering. Regression/detail: window rhythm regular, crenellation present, no spurious chimney/spire.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
