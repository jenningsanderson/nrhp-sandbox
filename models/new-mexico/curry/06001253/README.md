---
nrhp_ref: '06001253'
name: Lyceum Theater
state: new-mexico
county: curry
city: Clovis
address: 409 Main St.
gers_id: ce018255-3b68-4623-a4ee-1dd40f19fced
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.204965425
lat: 34.40226185
eave_height_m: 10.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001253
sculpt: sculpt.py
anchor:
  lon: -103.204965425
  lat: 34.40226185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c9d91521acd59c0d37602507b334140b7c6b13f1acd59c0fa2bbf677f33414054a0601022cd59c00031ae5d7f334140362b91fa21cd59c09187742e7b3341404c9d91521acd59c0d37602507b334140
  bbox:
  - -103.2052041
  - 34.4021967
  - -103.2047271
  - 34.4023256
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001253 — Lyceum Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1919-20 two-story poured-concrete/stucco theater, vaulted roof masked by stepped parapet, rear fly tower, recessed entry flanked by commercial spaces, ticket booth, rectangular marquee, vertical neon sign, second facade with four 15/15 stained-glass windows flanked by casements, pilasters and rounded stepping.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `ce018255-3b68-4623-a4ee-1dd40f19fced` v1, score 115.0, dist 0.0 m, area 609.0 m², Overture name 'Lyceum Theater', sources OpenStreetMap.

Exact name, score 115, point-in-footprint; long footprint fits auditorium depth from Main St. facade.

Anchor = primary footprint ring vertex-mean (-103.204965425, 34.40226185), never the NRHP point
(-103.20501858099999, 34.40229599200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 10.0 m / total 13.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Stepped parapet, four stained-glass facade windows, pilasters, ticket booth and vertical LYCEUM sign are weak/absent; red marquee slab only.

Stage-5 changes: stepped parapet across facade; four stained-glass windows with trim mullion grids; deeper pilasters; poster cases; vertical LYCEUM sign with seven letter panels; marquee border; side windows. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Four stained-glass windows enlarged with deep red glass, thick pale mullion grids and projecting pilasters between them; vertical LYCEUM sign widened with large letter panels; auditorium long sides given regular tall windows and pilasters; barrel-vault steps ribbed in trim so the vault reads as curved roof, not dark strips. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: duplicate larger footprints ignored. Vaulted roof and sign lettering simplified.

## Judge reviews

None yet — awaiting independent judge.
