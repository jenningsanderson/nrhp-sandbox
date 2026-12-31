---
nrhp_ref: "85000896"
name: "Stone Warehouse"
state: arizona
county: pinal
city: Casa Grande
address: "119 Florence St. in rear"
gers_id: d2f1e262-8437-4805-aa09-5da2ff3bd020
overture_version: 1
status: held
held_reason: "awaiting judge; large warehouse footprint"
lon: -111.7551524
lat: 32.87668535
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000896
sculpt: sculpt.py
anchor:
  lon: -111.7551524
  lat: 32.87668535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be0c6bcf51f05bc0307777ae397040409972cf0454f05bc046f58c333c704040bcb20b0657f05bc0afaa03c534704040e14ca7d054f05bc0992cee3f32704040be0c6bcf51f05bc0307777ae39704040
  bbox:
  - -111.7553115
  - 32.8765335
  - -111.7549933
  - 32.8768372
---

# 85000896 — Stone Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Inventory form in Photos PDF (Text not digitized), photo looking northwest viewed: single-story rectangular random-field-stone warehouse, low-pitched corrugated-metal hipped roof with crimped gable, three square windows uniformly in east and west facades at tops of walls with original bars, entry flanked by two windows symmetrically at top of facade wall.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 38.9 dist 1.1m area 461.7m2 30.5x15.2m, margin 24.2 over merged block; large footprint read as warehouse proper (photo long side + high windows), rear-of-Pioneer parcel shared with 85000919 but distinct GERS.

Chosen GERS `d2f1e262-8437-4805-aa09-5da2ff3bd020` v1, score 38.9,
dist 1.1 m, area 461.7 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.7551524, 32.87668535), never the NRHP point
(-111.755050902, 32.876672066000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 55.6°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.66, 0.58, 0.48, 1] texture `stone` (documented material,
not generic tan), roof [0.6, 0.62, 0.64, 1], accent [0.16, 0.18, 0.2, 1].
Heights eave 4.6 m / total 6.4 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.
