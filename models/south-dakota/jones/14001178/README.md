---
nrhp_ref: '14001178'
name: Murdo State Bank
state: south_dakota
county: Jones
city: Murdo
address: 205 Main
gers_id: ad5472f9-f979-4b30-bf33-e3e1152c52f9
status: held
held_reason: L-shaped outline vs rectangular bank/south common wall unverified (stage-5 bands/hood/north bays fixed)
footprint_problem: wrong-shape
lon: -100.71365099999998
lat: 43.889824000000004
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001178
sculpt: sculpt.py
anchor:
  lon: -100.71365099999998
  lat: 43.889824000000004
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000700000027c11bd2a82d59c0ad6bb41ce8f1454035423f53af2d59c0ad6bb41ce8f1454035423f53af2d59c0022ec896e5f145401e4e603aad2d59c0022ec896e5f145401e4e603aad2d59c08c31b08ee3f1454027c11bd2a82d59c08c31b08ee3f1454027c11bd2a82d59c0ad6bb41ce8f14540
  bbox: [-100.713826, 43.889757, -100.713429, 43.889896]
quality:
  verdict: HELD
  score: 3.30
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: L-shaped outline vs rectangular bank/south common wall unverified (stage-5 bands/hood/north bays fixed)
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 14001178 - Murdo State Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 5 beside itself; `rounds/stage-1..3.gltf` + `rounds/stage-5.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **held** (HELD, mean 3.30, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence

Text read (Section 7) + photos in Text PDF viewed (east front: 3 bays, pilasters, fanlight over door, large fixed windows with 4-pane transoms, stepped parapet); Photos PDF not digitized. One-story dark brown brick 1920, flat rubber roof, north elevation six bays, west two windows, south common wall, SW corner of Second/Main. Top candidate accepted by corner/east-front/north-bay convergence; L outline flagged wrong-shape, proportions inferred. No Mapillary needed.

Match: candidate GERS `ad5472f9-f979-4b30-bf33-e3e1152c52f9` v4, score 15.2, distance 24.8 m, area 421.7 m2, Overture height None. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 5.2 m, total 6.0 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 3.0, openings/bays 3.0, features 2.5, materials 3.5, footprint fit 2.5; mean 2.90; verdict **HELD**. Largest discrepancy: Stage-3 rectangular cornice/soldier/foundation bands span the L-notch as floating rails (az45/135), and the signature arched wood hood with brackets over the fanlight (Section 7 + Text-PDF photo) is only a flat arch window. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Bands clipped edge-by-edge to the L polygon (south common-wall edge carries no band; no floating bbox rails across the notch); projecting barrel arched wood hood with annulus face and stepped brackets added over the fanlight, pilasters deepened with caps so the centre bay reads recessed, stepped parapet given an intermediate step; north elevation rebuilt as six bays — four identical, fifth blank window over the vault, sixth window and door side by side with smaller four-pane window above the door — with north pilaster rhythm and caps. Regression/detail: windows regular, no floating geometry at az -45/45/-135, fanlight now hooded not flat. L outline vs rectangular bank/south common wall remains unverified (footprint fit unchanged until re-judge).

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `bd1103662cb6167f203955986c5115f340d7852c75705d40f12c8ea8dc678ff5` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.30, HELD); stage-3 mean was 2.90. No index edits in this round.
