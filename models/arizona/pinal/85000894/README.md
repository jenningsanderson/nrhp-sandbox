---
nrhp_ref: "85000894"
name: "Shonessy House"
state: arizona
county: pinal
city: Casa Grande
address: "115 W. Main Ave."
gers_id: 707085e6-8c48-427f-98b8-461fe7196247
overture_version: 4
status: held
held_reason: "awaiting re-judge stage-5; identity_held merged footprint shared with 85000893"
lon: -111.7560248
lat: 32.87548605
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000894
sculpt: sculpt.py
anchor:
  lon: -111.7560248
  lat: 32.87548605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c866a26362f05bc031e47dc113704040de9f9cb264f05bc0a0c6bdf90d704040bb140d0863f05bc07df612190c704040a5db12b960f05bc00f14d3e011704040c866a26362f05bc031e47dc113704040
  bbox:
  - -111.7561461
  - 32.8753692
  - -111.7559035
  - 32.8756029
---

# 85000894 — Shonessy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo viewed with two-story store behind: single-story rectangular adobe house, stuccoed, corrugated-metal gable roof, shed-roof rear (south in form) addition integral with single door + two small double-hung windows, veranda full length of main facade with corrugated-metal shed roof on slender posts attaching below eave, center single-leaf door flanked by rectangular double-hung windows.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

DUPLICATE GERS with 85000893: same point-in-footprint score 90.0 footprint 268.8m2 contains both (merged). House segment modelled u -11.8..-5.2 around its NRHP point, store segment in its own script. identity_held merged/shared.

Chosen GERS `707085e6-8c48-427f-98b8-461fe7196247` v4, score 90.0,
dist 0.0 m, area 268.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.7560248, 32.87548605), never the NRHP point
(-111.75605563399995, 32.87540311200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 56.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.88, 0.76, 1] texture `stucco` (documented material,
not generic tan), roof [0.6, 0.62, 0.64, 1], accent [0.2, 0.18, 0.14, 1].
Heights eave 3.4 m / total 5.0 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: shallower panelled corrugated gable, veranda posts moved to gaps so centre door/flanking windows unobscured. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.
