---
nrhp_ref: 80000300
name: Greeley House
state: new-hampshire
county: rockingham
city: East Kingston
address: E of East Kingston on NH 108
gers_id: 8f15b10e-0b87-4075-90ea-343b07b0538f
overture_version: 4
status: finished
held_reason: null
lon: -70.9946886
lat: 42.9217292
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000300
sculpt: sculpt.py
anchor:
  lon: -70.9946886
  lat: 42.9217292
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001542bdcfa7bf51c00a51195af8754540bc276ac4a7bf51c0c078060dfd754540d9f5c1e8a8bf51c0d2b5e512fd754540cdd4daeaa8bf51c0eae34636fc754540736f3436aabf51c091e0fc3cfc754540d9aa6e3faabf51c0c28aae66f87545401542bdcfa7bf51c00a51195af8754540
  bbox:
  - -70.9947661
  - 42.9216416
  - -70.9946147
  - 42.9217857
publishable: true
footprint_problem: unsure-match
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

# 80000300 — Greeley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1718 two-and-one-half-story clapboard Georgian house, central chimney, five bays first story / three bays second on main facade, batten oak door with triangular pediment, shed-roofed saltbox rear addition with second-story gable on east rear roof, attached one-story gabled rear ell with exterior chimney, prominent at bend of Depot Road (NH108) north side. Photo: weathered clapboard, door right of center, large central chimney, saltbox profile at east gable.

## Match decision

Chosen 8f15b10e score30.9 dist9.1m area171.3m2, only candidate within 100m; 12.3m five-bay width + saltbox depth + NE rear-ell notch converge with description. Below 34: assumptive, identity_held. All other candidates >120m.
Anchor = footprint ring vertex-mean (-70.9946886, 42.9217292), never the NRHP point
(-70.99483938799995, 42.921821247000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 0°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 5.6 m / total 8.6 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Saltbox rear roof rebuilt as ONE clean plane from ridge (v=-4.1, 8.6m) to rear eave (v=3.4, 3.2m) with pentagon end walls following the saltbox profile -- no intersecting shed/gable planes or jutting triangles; rear dormer/gable reseated on that plane; accent desaturated. Judge 2/4/3/3/3=3.0 HELD, unsure-match.

## Judge reviews

# Judge review — 80000300 Greeley House
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 2/4/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Saltbox rear roof planes intersect/jut through the main gable roof in the render; rebuild rear shed slope as one clean plane from ridge to rear eave
footprintProblem: unsure-match
Section 7/photo: 2.5-story clapboard Georgian house, central chimney, five bays first story/three bays second, batten door with triangular pediment right of centre in photo, shed-roofed saltbox rear addition with second-story gable on east rear roof, one-story gabled rear ell with exterior chimney.
Front bay rhythm, offset door, central and ell chimneys, door pediment mass and rear dormer/gable are present.
The rear roof geometry is the major regression: overlapping shed/gable planes produce sharp jutting triangles, and red-brown accent foundation/chimneys are too saturated against weathered clapboard.
Assumptive match scrutinised: only candidate within 100m at 9.1m, five-bay width plus saltbox depth/rear-ell notch converge, so identity is plausible but unconfirmed.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Assumptive identity still unconfirmed; rear dormer/gable is small and barely legible on the saltbox plane
footprintProblem: unsure-match
Improvement vs prior 3.0: saltbox rear roof is now one clean plane ridge-to-eave with pentagon end walls; jutting intersecting triangles of stage 3 are gone, no regression.
Five-bay/three-bay front, offset pedimented door, central and ell chimneys retained; accent desaturated against weathered clapboard.
Identity plausible by size/saltbox/ell convergence but remains flagged unsure-match.
