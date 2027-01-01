---
nrhp_ref: '75000994'
name: Wohlheter, George, House
state: minnesota
county: martin
city: Fairmont
address: 320 Woodland Ave.
gers_id: ef009cf5-8838-4533-a534-5e95f0b7ec6e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 30.6/9.4m, footprint too-small'
lon: -94.4693713
lat: 43.64649492
eave_height_m: 9.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000994
sculpt: sculpt.py
anchor:
  lon: -94.4693713
  lat: 43.64649492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007859b851099e57c03f15dcb4bed24540fbf2b85e099e57c0852bfb09c2d24540b33d1f0a0b9e57c0a372b8fbc1d2454030a41efd0a9e57c0f21b70a7bed245407859b851099e57c03f15dcb4bed24540
  bbox:
  - -94.4694238
  - 43.6464433
  - -94.4693188
  - 43.6465466
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 30.6/9.4m, footprint too-small'
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000994 — Wohlheter, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1899 Wohlheter Mansion: imposing three-story frame residence on high stone foundation, Queen Anne/Neoclassical transition; two-story portico with four Corinthian columns reached by seven steps, Palladian tripartite entrance echoed above by portal to balustraded balcony on carved brackets, massive three-story corner tower adjacent to portico, multigabled roof, soaring fluted chimneys, pedimented lower windows, curved second-level windows, plain upper windows with wide views, garland/swag cornice. Section 7 read; Photos PDF viewed (front perspective with round tower).

## Match decision

Chosen GERS `ef009cf5-8838-4533-a534-5e95f0b7ec6e` v4, score 30.6, dist 9.4 m,
area 92.9 m², sources Microsoft ML Buildings, margin 16.6 over next candidate.
Assumptive match: nearest footprint 9.4 m east of NRHP point on Woodland Ave, score 30.6, area 92.9 m2, margin 16.6 over next; 11.2x8.2 m outline is small for the mansion (porch/tower may be under-captured), identity_held flagged.
Anchor = footprint ring vertex-mean (-94.4693713, 43.64649492), never the NRHP point
(-94.46953898999999, 43.64650370600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.4×8.4 m frame (u at 90°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 9.4 m / total 12.6 m. Eave 9.4 m / total 12.6 m tower roof from three stories on high foundation and photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 75000994 Wohlheter, George, House

Scores: 2.5/3/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint (92.9 m2, ~11x8 m) under-captures the three-story mansion, compressing tower and two-story portico into a plain rectangular block with a hip roof instead of the multigabled roofline
footprintProblem: too-small

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Portico with four columns, balcony rail, seven steps, corner tower cylinder, tall chimneys, high stone foundation and light frame walls gesture at the photo/Section 7, but proportions are squeezed and identity is assumptive (score 30.6). Tower reads as a small cone-capped drum, not the massive three-story round tower. Regression/detail: stage-3 = candidate; windows regular, chimneys present and tall as documented, no signage issues.
