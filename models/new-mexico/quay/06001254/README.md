---
nrhp_ref: '06001254'
name: Odeon Theater
state: new-mexico
county: quay
city: Tucumcari
address: 123 South Second St.
gers_id: 6b71a901-8dd7-4c4a-8979-360292110031
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.72649038333333
lat: 35.178208649999995
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001254
sculpt: sculpt.py
anchor:
  lon: -103.72649038333333
  lat: 35.178208649999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c368b16f82ee59c09d5c9dadcd9641402c0483b57bee59c061a010a6cd9641409744acb47bee59c0904c874ecf964140cde440b47bee59c0fa8678dad0964140f4098fec80ee59c00cc457e0d096414064496f6e82ee59c0364305e2d0964140c368b16f82ee59c09d5c9dadcd964140
  bbox:
  - -103.7267112
  - 35.1781509
  - -103.7263003
  - 35.1782496
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001254 — Odeon Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1936 two-story stucco-faced clay-tile Odeon Theater, flat roof/stepped parapet, glass block, geometric facade molding, fluted vertical column above parapet, Art Deco Odeon sign, recessed inclined entry with ticket booth, poster cases, four narrow upper windows and rectangular marquee.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `6b71a901-8dd7-4c4a-8979-360292110031` v2, score 25.0, dist 184.9 m, area 410.1 m², Overture name 'Odeon Theater', sources OpenStreetMap.

Exact-name reassignment: rejected nearest 146.8 m2 building as too small/wrong; chosen Odeon Theater footprint, NRHP point offset 184.9 m.

Anchor = primary footprint ring vertex-mean (-103.72649038333333, 35.178208649999995), never the NRHP point
(-103.72749467199998, 35.179924637000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.6 m / total 10.6 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Stepped parapet, fluted vertical column, glass block, poster cases and Odeon sign weak; red marquee slab only.

Stage-5 changes: stepped parapet across facade; fluted vertical column with flute bars; glass-block panels with grids; poster cases; ODEON letter panels on enlarged sign; marquee border; side windows. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Fluted column enlarged to a full-height projecting Deco fin with thick red flutes and large ODEON letter panels on its face; glass-block panels enlarged with bold grids; poster cases enlarged; long sides fenestrated with pilasters. Exact-name footprint offset from NRHP point remains flagged, footprint unchanged. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: NRHP point offset. Sign lettering and inclined entry simplified.

## Judge reviews

None yet — awaiting independent judge.
