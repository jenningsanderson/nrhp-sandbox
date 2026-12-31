---
nrhp_ref: 100004287
name: Dearborn Chemical Company Warehouse
state: hawaii
county: Honolulu
city: Honolulu
address: 941 Waimanu St.
gers_id: 8a0a4913-12d4-485c-8a45-41bc2c1cdd9e
status: finished
held_reason: null
footprint_problem: none
lon: -157.85326683333332
lat: 21.297878383333334
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004287
quality:
  verdict: PASS
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (stage-3) PASS, no fix/re-judge needed; see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.85326683333332
  lat: 21.297878383333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000009f33b3e04fbb63c0cf48298d3d4c3540e9f3acff4ebb63c05c08cd09354c3540a6e5513b4dbb63c003fa8e2b3f4c3540d93807744bbb63c022646a5c494c35408f780d554cbb63c095a4c6df514c35409f33b3e04fbb63c0cf48298d3d4c3540
  bbox: [-157.8535007, 21.2976843, -157.8529606, 21.2981243]
publishable: true
---

# 100004287 - Dearborn Chemical Company Warehouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: Text PDF digitized with embedded photos 1-2 exterior viewed; separate Photos PDF not digitized (placeholder PNG). Quality verdict PENDING-JUDGE.

## Evidence

Single-story concrete warehouse 54x190ft, 3 bays wide ends, 12 bays long sides, pilasters each bay, pedimented gable ends with parapet/chevron + 1928 bas-relief, industrial steel 30-pane windows, centre entry bays with transoms, corrugated metal gable roof; 1965 flat-roof addition 12x186x12ft on Ward Ave (NW) side with display windows. Photos 1-2 exterior viewed.

## Match decision

Top 8a0a4913 'Patagonia' (1028m2, score90, point-in): rectangle 56.5x18.3m matches 190ft length + 54ft warehouse + 12ft addition width (66ft=20m approx); current retail tenant name, historic warehouse shell. Neighbours cc732edf/343afb85 rejected (separate blocks SE). Footprint fits, flagged none; addition included.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 6.2 m, total 9.6 m (evidence in sculpt.py/README above).
Wall [0.85, 0.82, 0.75, 1], roof [0.6, 0.62, 0.6, 1], accent [0.35, 0.38, 0.4, 1], texture concrete.

## Gaps

Footprint problem: none. pending independent judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
