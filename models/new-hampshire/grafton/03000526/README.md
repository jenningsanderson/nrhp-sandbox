---
nrhp_ref: 786774
name: Abbie Greenleaf Library
state: new-hampshire
county: grafton
city: Franconia
address: 439 Main St.
gers_id: f8f5f749-e945-449e-be61-cf28fae0cca4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-0): assumptive reassigned 17.3m match
  (117.9m2 main-block scale, top candidate rejected too small); rear addition placement/hip
  roof inferred beyond chosen footprint, footprint fit 2 (JUDGE)'
lon: -71.7431939
lat: 44.227687200000005
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000526
sculpt: sculpt.py
anchor:
  lon: -71.7431939
  lat: 44.227687200000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd94151e8fef51c0d59d8257261d4640dad59a9c90ef51c081e1a650271d46405cf635dc91ef51c0ee19d35d231d46403fb5b05d90ef51c042d6ae64221d4640bd94151e8fef51c0d59d8257261d4640
  bbox:
  - -71.7432776
  - 44.2276121
  - -71.7431102
  - 44.2277623
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-0): assumptive reassigned 17.3m
    match (117.9m2 main-block scale, top candidate rejected too small); rear addition
    placement/hip roof inferred beyond chosen footprint, footprint fit 2 (JUDGE)'
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000526 — Abbie Greenleaf Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: identity_held: assumptive match, see match decision. No judge scores claimed; awaiting independent judge.

## Evidence

1912 Jacobethan Revival, yellow Indiana brick, stone quoins/surrounds, red ceramic tile lateral gable roof, interior end chimneys; main block 46x23 ft, shallow gabled central pavilion, center oak door with sidelights, triple mullioned windows with stained-glass transoms either side, eyebrow dormers above, east/west elevations two double mullioned windows, raised basement. 1971 rear addition 28x30 ft via connector not in chosen footprint. Photo 1 (front, snow) viewed.

## Match decision

REJECTED top 71ee5882 (54.1 m2, 7.8x6.9 m, score 34.5, 5.5 m): too small for either 46x23 ft main block (~98 m2) or 28x30 ft addition (~78 m2). Reassigned f8f5f749 (117.9 m2, 14.6x8.0 m = 48x26 ft, 17.3 m, score 22.7) matching main-block size/orientation; assumptive, identity_held. Rear addition/connector not modelled (no defensible footprint in candidates).
Chosen GERS `f8f5f749-e945-449e-be61-cf28fae0cca4` v4, score 22.7, dist 17.3 m,
area 117.9 m², sources ['Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-71.7431939, 44.227687200000005), never the NRHP point
(-71.74348507099995, 44.22768269000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 65°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): modelled 1971 rear addition at nomination size 28x30 ft via connector behind main block (placement/height inferred, no candidate footprint; identity still held); eyebrow dormers rebuilt as low wide stepped arcs instead of roof boxes; stone quoins added at all four corners as alternating blocks; front/rear windows made true triple mullioned units with stained-glass transom strip. Regression check: window rhythm regular, silhouette unchanged on front.

Heights eave 5.2 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 03000526 Abbie Greenleaf Library
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Identity/addition unresolved: assumptive 17.3m match and 1971 rear addition/connector unmodelled; verify footprint before detailing.
footprintProblem: unsure-match
Main 14.8x8m block, lateral red-tile gable, central pavilion, triple windows and end chimneys match Section 7/photo.
Eyebrow dormers are crude roof boxes, not eyebrow curves; quoins only at front corners.
Yellow brick/red roof palette is right; stone surrounds simplified.
Footprint size fits 46x23ft main block, but no name/address convergence and addition absent, so identity held.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Identity still unverified (assumptive 17.3 m match); rear addition placement/hip roof inferred beyond chosen footprint.
footprintProblem: unsure-match
Stage 5 improves on prior 3.4: addition+connector at nomination size, stepped eyebrow dormers, four-corner quoins and triple/transom units all read correctly, front rhythm regular with no regression.
Addition windows are regular but its siting/height are invented, so footprint fit cannot rise above 2.
