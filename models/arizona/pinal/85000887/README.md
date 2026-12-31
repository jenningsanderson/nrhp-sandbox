---
nrhp_ref: "85000887"
name: "Laundry Building"
state: arizona
county: pinal
city: Casa Grande
address: "Rear of 309 W. 8th"
gers_id: 3edc9cf2-32ba-4345-b040-5dca9bbfc424
overture_version: 2
status: held
held_reason: "awaiting re-judge stage-5; identity_held assumptive nearest<=25m, score<34"
lon: -111.75708142
lat: 32.880283
eave_height_m: 6.4
total_height_m: 7.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000887
sculpt: sculpt.py
anchor:
  lon: -111.75708142
  lat: 32.880283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a76f3e1a73f05bc0005d8f1daf7040408f9a650575f05bc0d0aae001af7040409aa443f174f05bc08bdc781cab704040e919b10573f05bc0ba8e2738ab704040a76f3e1a73f05bc0005d8f1daf704040
  bbox:
  - -111.7571424
  - 32.8802219
  - -111.7570204
  - 32.8803441
---

# 85000887 — Laundry Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo looking north viewed: two-story adobe/stucco laundry on alley, low-pitched corrugated-metal gable, extended west after 1922; south facade door offset west, four double-hung windows (two per floor), second-floor east door to removed veranda/stair, west addition small square first-floor + large second-floor window, rear wood stair to west second-floor entry, one-story wing intersecting west addition with low gable, entry with sidelights, small square windows; exposed adobe in disrepair.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Nearest footprint 21.4m, score 18.6, 144.1m2, 13.2x11.0m; rear-of-309-W-8th alley address explains point offset, but no road/name convergence in match data, so assumptive identity_held. Next candidates 27.9m/258m2 and 28.9m/48m2 rejected on distance/size.

Chosen GERS `3edc9cf2-32ba-4345-b040-5dca9bbfc424` v2, score 18.6,
dist 21.4 m, area 144.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.75708142, 32.880283), never the NRHP point
(-111.75679147699998, 32.88022460600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -88.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.82, 0.66, 0.48, 1] texture `stucco` (documented material,
not generic tan), roof [0.6, 0.62, 0.64, 1], accent [0.16, 0.2, 0.22, 1].
Heights eave 6.4 m / total 7.15 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: low-pitched panelled corrugated gable (ridge 7.15m, no hip/gaps), west wing shrunk, front openings regularised clear of corner door. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.
