---
nrhp_ref: '96001570'
name: Harrisville Grade School
state: west-virginia
county: ritchie
city: Harrisville
address: 217 W. Main St.
gers_id: 96e3de5a-e4de-423d-bb43-85b7a9291c85
overture_version: 4
status: finished
held_reason: null
lon: -81.053909725
lat: 39.209495662500004
eave_height_m: 7.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001570
anchor:
  lon: -81.053909725
  lat: 39.209495662500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c4ad275f754354c03f74417dcb9a4340c6771849714354c07a02bc60cb9a43409ce16135714354c09a1ce32fd29a43406095664e724354c0d6d86f37d29a43406cb64d4c724354c0c481ebe5d29a4340896a0025744354c07cbb80f2d29a4340e8894226744354c0f47b5171d29a434005589a4a754354c02f38de78d29a4340c4ad275f754354c03f74417dcb9a4340
  bbox:
  - -81.0540388
  - 39.2093316
  - -81.0537847
  - 39.2095626
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001570 — Harrisville Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

2-story brick school, stone foundation, low hip roof, north projecting wing with triangular pediment on brick pilasters, semicircular 8-light pediment window, dentil cornice, paired entrance doors arched transom + stoop cover, arched 2/2 windows hooded lintels/stone sills, recessed sides 2 arched windows/level, east/west 5 bays with end chimneys, south rear 6 bays, octagonal cupola (1904). Photo north front: pedimented centre, 3 arched windows above entrance.

## Match decision

Point-in-footprint score 90, 520 m2 incl. 1904 rear addition; accepted.
Anchor = footprint ring vertex-mean (-81.053909725, 39.209495662500004),
never the NRHP point [-81.05392244099994, 39.20941394000005]. Footprint 520.1 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.8 m, total 11.6 m from nomination
description + photo proportion; Overture height 6.803089141845703 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 96001570 Harrisville Grade School

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (2-story brick, stone foundation, low hip roof, north projecting wing with triangular pediment on brick pilasters, semicircular 8-light pediment window, dentil cornice, paired doors arched transom + stoop cover, arched 2/2 windows hooded lintels/stone sills, recessed sides 2 arched windows/level, east/west 5 bays with end chimneys, south rear 6 bays, octagonal cupola 1904) and Photo north front (pedimented centre, 3 arched windows above entrance); candidate render and sculpt.py inspected, geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-story brick block, low hip roof, projecting pedimented north wing and rear addition volume read correctly; hip is heavy/dominant in render and cupola is undersized/flattened on the ridge. |
| Openings/bays | 3.5 | North 3 upper / 2 + paired-door lower, recessed sides 2/level, east/west 5 bays, south 6 bays all match counts, arched heads throughout; west secondary entrance + paired half-arched upper centre and south basement windows/pilaster division not distinguished, semicircular pediment window is a plain arch. |
| Features | 3.5 | Pediment wing, stoop cover, cornice band, 4 end chimneys, octagonal cupola present; brick pilasters/quoins, hooded lintels and dentils token/absent, stoop is a solid trim block. |
| Materials/color | 3.5 | Red brick, pale stone foundation/trim, dark asphalt hip match photo/text; lintel/sill contrast weak, roof near-black. |
| Footprint fit | 3.5 | Point-in-footprint, 520.1 m2 incl. 1904 rear addition; modelled plan area converges closely, rectangular block approximates trace, stoop projects beyond. |

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Octagonal cupola undersized and pediment semicircular window/pilasters tokenised, weakening the north-front identity despite correct bay counts.

Specific fix instructions:
- Enlarge/raise octagonal cupola to photo proportion; make pediment window a true semicircular 8-light fanlight, add wing pilasters and hooded lintels.
- Distinguish west entrance bay and south basement/pilaster division in a later round; keep regular arched bay rhythm (no regression).
- Regression/detail pass: openings regular, silhouette pediment/hip/cupola correct, no spire/statue-type error. No prior judged round.

footprintProblem: none
