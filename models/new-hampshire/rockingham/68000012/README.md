---
nrhp_ref: 68000012
name: Wentworth--Gardner House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 140 Mechanic St.
gers_id: a9141d6f-36b4-4732-8248-87fa5aeefa77
overture_version: 2
status: finished
lon: -70.750222
lat: 43.0744858333
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000012
sculpt: sculpt.py
anchor:
  lon: -70.750222
  lat: 43.0744858333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000058e36c3a02b051c08f1ce90c8c894540a4cdcc2706b051c02544543c8989454039d55a9805b051c0a39982908789454045b75ed303b051c0a23726d5888945407555a01603b051c0af8ff3a3868945401d893cee00b051c01acae42f8889454058e36c3a02b051c08f1ce90c8c894540
  bbox:
  - -70.7503757
  - 43.0744214
  - -70.7500568
  - 43.0745865
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000012 — Wentworth--Gardner House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1760 Wentworth-Gardner, 2.5-story frame hipped roof dormers, Georgian center-hall, 2 interior chimneys, ell southwest, north elevation ornate entrance 12-panel door Corinthian pilasters modillioned architrave gooseneck pediment pineapple, 9/9 ground windows triangular pediments, upper flat lintels modillioned cornice, 3 dormers pair triangular flanking segmental 6/6, broad beveled clapboards imitating stone, prominent wooden quoins, other sides narrow clapboard. Photo viewed east/north: pale 5-bay hip dormers chimneys.

## Match decision

confident: top score93.4 dist1.6 area232.2; main block + SW ell in footprint; 84.3m2 south neighbour rejected. Chosen GERS `a9141d6f-36b4-4732-8248-87fa5aeefa77` v2, score 93.4, dist 1.6 m,
area 232.2 m². Anchor = footprint ring vertex-mean (-70.7502220, 43.0744858),
never the NRHP point (-70.75014611373894, 43.07442012904151).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -50°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

Heights eave 7.4 m / total 10.6 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 68000012 Wentworth--Gardner House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Model the gooseneck pediment with pineapple and make the center dormer segmental, flanking dormers triangular
footprintProblem: none
2.5-story hipped main block plus southwest ell fills the 235 m2 footprint well; eave/ridge proportions match the photo.
North front is a regular 5-bay rhythm with 3 dormers, triangular pediment slabs over ground windows, brackets and quoin blocks.
Door surround is only a slab: Corinthian pilasters, modillioned architrave and gooseneck/pineapple silhouette are missing; all dormers are identical.
Buff clapboard is plausible for the stone-imitating north front but too tan for the other sides; chimneys are grey-brown, not brick.
Ell elevations are sparse/blank on the long side, the main regression risk in a fix round.
