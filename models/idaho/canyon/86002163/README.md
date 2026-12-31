---
nrhp_ref: '86002163'
name: Wiley, Orton H., House
state: idaho
county: canyon
city: Nampa
address: 524 E. Dewey
gers_id: 583a0ac2-2e07-4a9a-ad63-5879d687deb6
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.5660704
lat: 43.563685113
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002163
sculpt: sculpt.py
anchor:
  lon: -116.5660704
  lat: 43.563685113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002364c5153c245dc0e6023c0e28c8454046de83213c245dc0dc1e735424c84540d15735ad39245dc0d0e6824424c845402a5b7fa639245dc01c64ed4a26c84540e338f06a39245dc0f2e43f4926c84540a77c636339245dc01b7222b028c84540fa4674cf3a245dc0156d33ba28c84540b885f8d13a245dc01587d80528c845402364c5153c245dc0e6023c0e28c84540
  bbox:
  - -116.5661701
  - 43.5636068
  - -116.5660027
  - 43.5637429
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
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

# 86002163 — Wiley, Orton H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

detached brick residence corner Ivy/Dewey, central block two-story rectangular shallow east-west gable exposed eaves, two outset one-story ells: gabled front south wing full length front wall roof perpendicular main, one-story gabled northeast wing outset north/east roof parallel, three-bay front centered panel door two double-hung sash either side, second story small sliding window flanked sash, 5-over-1 sash/five-light fixed, common bond soldier courses bands lintels/story/foundation, slanted header sills, decorative piers corners/door stepped eaves, two brick chimneys east wall + centered rear, concrete foundation, cloth awnings front door/windows. Photo view from southeast.

## Match decision

nearest named Wiley Alumni House dist2.5m score55.1 area175m2 14.9x13.2m.
Anchor = footprint ring vertex-mean (-116.566070400, 43.563685113), never the NRHP point
(-116.565978772, 43.56365566900007). Overture 2026-12-16.0, GERS 583a0ac2-2e07-4a9a-ad63-5879d687deb6 v2,
score 55.1, dist 2.5m, area 175.1m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.3, 0.23, 1], roof [0.34, 0.3, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: NE ell extent approximate within outline. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 3.0/3.5/3.5/4.0/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Gable roofs are much steeper than the shallow documented roofs and cloth awnings are flat slabs
footprintProblem: none
