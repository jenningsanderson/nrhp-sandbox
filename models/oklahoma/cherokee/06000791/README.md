---
nrhp_ref: 06000791
name: Franklin, M.E., House
state: oklahoma
county: cherokee
city: Tahlequah
address: 415 N. College Ave.
gers_id: ed7737c4-12ae-4698-bbdd-70b885bba529
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held split-footprint candidate
lon: -94.97037843
lat: 35.91733685
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000791
sculpt: sculpt.py
anchor:
  lon: -94.97037843
  lat: 35.91733685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e6bd7b911abe57c076919d126bf54140b2964c5f19be57c04c5aa7806af5414047b5e3e118be57c0e083d72e6df541401ccea1b11bbe57c068d773886ef541409e7b0f971cbe57c07dcad69f69f54140fe8980f91abe57c0b36d07d968f54140e6bd7b911abe57c076919d126bf54140
  bbox:
  - -94.970495
  - 35.9172622
  - -94.9702687
  - 35.9174357
publishable: false
footprint_problem: none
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
    iteration continues; awaiting judge; identity_held split-footprint candidate
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000791 — Franklin, M.E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held split-footprint candidate. No judge scores claimed; awaiting independent judge.

## Evidence

1931 M.E. Franklin 'Castle', 2-story+basement Late Gothic Revival native random-rubble stone, castellated towers all four corners (NE entry tower 4 levels), front-gabled red tile/asphalt roof, arched batten door, metal 8-pane casements concrete sills, porches/terraces, stone chimneys. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `ed7737c4-12ae-4698-bbdd-70b885bba529` v4, score 21.3, dist 18.7 m,
area 224.9 m², sources Microsoft ML Buildings, name None.
REJECT nearest 138m2 narrow strip fragment; choose 225m2 candidate score21.3 dist18.7m by size/shape, identity_held split footprint.
Anchor = footprint ring vertex-mean (-94.97037843, 35.91733685), never the NRHP point
(-94.97055055699997, 35.917579483000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.99×18.21 m block on footprint axes
   (u at 38.2°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held split-footprint candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.8 m / total 9.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
