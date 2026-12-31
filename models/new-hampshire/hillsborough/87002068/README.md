---
nrhp_ref: 87002068
name: Straw, William Parker, House
state: new-hampshire
county: hillsborough
city: Manchester
address: 282 N. River Rd.
gers_id: 95ad7f6f-5ca1-4a58-9d1a-e24e3c11bd41
overture_version: 2
status: finished
held_reason: null
lon: -71.46875383888889
lat: 43.007515644444446
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002068
sculpt: sculpt.py
anchor:
  lon: -71.46875383888889
  lat: 43.007515644444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000000000000000de51c04f61003cfd80454023b9a1ce01de51c0858e67e1fc804540ac9f484101de51c0ed0f94dbf6804540d5bf35c101de51c07c9c69c2f68045405e3013a001de51c0be912f57f5804540e85bd54801de51c0f448cd68f5804540dcb0b7de00de51c061c9b0e5f08045408fa3def8ffdd51c0c632fd12f18045402aadbf2500de51c0b97e0bfcf2804540ee66fcb1ffdd51c06cb3b112f380454000bbe4c9ffdd51c07d321015f48045406ce7a0f0fedd51c0245dd83ff4804540dd71d41bffdd51c0e1f14817f6804540374aa82afedd51c070da4246f68045405adb6f48fedd51c06f78e68af7804540cb79104cffdd51c0f9d1ba57f78045404e41237dffdd51c02708686cf9804540008dd2a5ffdd51c0578c0464f98045400000000000de51c04f61003cfd804540
  bbox:
  - -71.4688603
  - 43.0073516
  - -71.4686381
  - 43.0077281
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 87002068 — Straw, William Parker, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: assumptive match: nearest footprint 8.1m with porte-cochere projection; identity_held. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1923 William Parker Straw House, Tudor Revival, 2.5-story red brick, laterally extended plan in 3 cubic volumes with smaller garage/garden-porch end volumes, steep grey slate hip roof, 4 tall rectangular brick chimneys, projecting eaves/copper gutters, stucco + half-timber gable dormers and entry pavilion, leaded casements + irregular 6/6 sash, belt course at first-story window heads, east facade to N River Rd with entry hidden under porte cochere on brick piers with copper roof. Photo 1 east facade (tree-obscured) viewed.

## Match decision

Chosen 95ad7f6f 381.4m2 dist8.1m score31.9, long N-S laterally-extended outline with east porte-cochere projection (u -1.3..3.1, v to -9.3), 2 floors/hipped in Overture; rejected 4d0f96d0 737.1m2 dist13m (oversize, other named occupant). Assumptive nearest <=25m, identity_held. Identity: assumptive. Score 31.9, dist 8.1 m,
area 381.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.46875383888889, 43.007515644444446), never the NRHP point
(-71.46862981499999, 43.00739230500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 97.7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.
4. Judge gate: 3/3/3/4/3 = 3.2, HELD. Largest discrepancy: stucco/half-timber entry pavilion and gable dormers missing; regular sash rhythm.
5. Fix round: stucco + half-timber entry pavilion projecting under the porte cochere with its own gable and door; half-timber dormer faces with leaded casements; east windows re-rhythmed as paired leaded casements + irregular 6/6 sash; three cubic volumes made legible by stepped eaves/ridges and a garden-porch end volume added. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 6.4 m / total 9.6 m. Eave 6.4m/total 9.6m ridge (chimneys 10.6m), 2.5-story steep slate hip from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 87002068 Straw, William Parker, House
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Model the stucco/half-timber entry pavilion and gable dormers and break the regular sash rhythm into documented leaded casements/irregular 6/6.
footprintProblem: unsure-match

Laterally extended brick volumes under steep slate hips, four tall chimneys, belt course and porte cochere on brick piers with copper hip roof match text and the tree-obscured east photo.
Only two main volumes plus garage end are differentiated; the third cubic volume and smaller garden-porch end volume are not legible.
Windows are a regular invented rhythm, dormers are plain (no half-timber), and the entry pavilion is just a door under the porte cochere.
Identity assumptive (8.1 m, score 31.9) though the porte-cochere projection is distinctive; footprint fit capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Assumptive identity still caps footprint fit; porte-cochere roof reads slate-grey rather than copper and rear/end windows remain an invented regular rhythm.
footprintProblem: unsure-match
Stucco/half-timber entry pavilion under the porte cochere, half-timber dormer faces with leaded casements, and paired-leaded/irregular-6/6 east rhythm fix the prior largest discrepancy.
Three cubic volumes now read via stepped eaves/ridges plus garden-porch end volume; no regression vs stage 3, improvement from prior mean 3.2.
