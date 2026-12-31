---
nrhp_ref: '86002624'
name: Carminatti--Perham House
state: arizona
county: pinal
city: Florence
address: Sixth and Florence Sts.
gers_id: a1d3c910-3c4a-4c1b-a640-67d0eeffdd3f
overture_version: 4
status: held
held_reason: 'identity_held: small margin'
lon: -111.38360727
lat: 33.03577113
eave_height_m: 3.5
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002624
sculpt: sculpt.py
anchor:
  lon: -111.38360727
  lat: 33.03577113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cfee35a98dd85bc050768e5c928440404da088458cd85bc0443e9e4c928440406be745378cd85bc03c8963b89584404005ee8a2a8dd85bc0cb434bc3958440404dcbfe2f8dd85bc08ab6195d94844040351367a08dd85bc00734226294844040cfee35a98dd85bc050768e5c92844040
  bbox:
  - -111.3836463
  - 33.0357147
  - -111.3835581
  - 33.0358204
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: small margin'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002624 — Carminatti--Perham House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Florence form in Photos PDF (Text not digitized), photo looking north viewed: one-story Late Transitional adobe house 1910-1912, dimensions 40x20ft, rough textured stucco, earth foundation, hip sheet-metal roof exposed rafters, 1/1 wood double-hung windows, central wood entry glazing panels + transom, no porches, utilitarian outbuilding noncontributing.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 34.8 dist 5.2m area 79.5m2 L-shaped 11.6x7.9m close to documented 74m2, margin only 1.7 over 149.3m2 rectangle south-west rejected on area/dimensions; identity_held small margin. Modelled walls are footprint extents (front width narrower than 40ft dimension).

Chosen GERS `a1d3c910-3c4a-4c1b-a640-67d0eeffdd3f` v4, score 34.8,
dist 5.2 m, area 79.5 m², sources Microsoft ML Buildings, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.38360727, 33.03577113), never the NRHP point
(-111.38351821099997, 33.035684987000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 88.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.84, 0.72, 0.56, 1] texture `stucco` (documented material,
not generic tan), roof [0.62, 0.64, 0.66, 1], accent [0.22, 0.18, 0.13, 1].
Heights eave 3.5 m / total 5.2 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Judge reviews

# Independent judge — 86002624 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: hipped sheet-metal roof is steeper and more overhanging than the photo, and the central entry with glazing/transom is only partly legible
footprintProblem: none

## Critique
One-storey adobe house, hip metal roof with exposed rafter tails, stucco walls, no porch, and 1/1 double-hung windows match the form; colours plausible. Rough stucco texture and earth foundation are flattened. Footprint score 34.8, 79.5m2 L-shape close to documented 40x20ft (74m2), margin small (identity_held) but area/dimensions converge and the 149.3m2 alternative was rightly rejected on size.

## Regression / detail check
Stage 3 = candidate. No regression: regular windows stayed regular, rafters are evidence-based detail, no invented porch/chimney/dormer.
