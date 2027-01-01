---
nrhp_ref: '99000453'
name: Stubbins, George E., House
state: iowa
county: Hancock
city: Britt
address: 248 1st Ave. SW
gers_id: d5fd5e4c-5419-43b1-be3b-2af75e7a5e1a
status: held
held_reason: "Independent re-judge below bar (mean 3.30): Cross-gables, vergeboards, finials, canted bay, oriel bulls-eye and densified Eastlake porch all improved, but the dominant hip roof still swallows the gables and porch sawed-work reads small against the elaborate Queen Anne photos; siding colour unverified (B/W)."
footprint_problem: none
lon: -93.80338137
lat: 43.09466256
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000453
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "Independent re-judge below bar (mean 3.30): Cross-gables, vergeboards, finials, canted bay, oriel bulls-eye and densified Eastlake porch all improved, but the dominant hip roof still swallows the gables and porch sawed-work reads small against the elaborate Queen Anne photos; siding colour unverified (B/W)."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.80338137
  lat: 43.09466256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b00000071c0f8b3697357c00e87a5811f8c4540cf4c309c6b7357c0678aef7a1f8c4540a5cd829a6b7357c00e1714611e8c4540c944a56c6c7357c050d88f5e1e8c454040a6b5696c7357c063bf828f1c8c454082e3326e6a7357c0333be6971c8c4540b2c68fe7697357c0e62d0db21b8c4540770d9f19697357c0f1796a9a1c8c4540956b651d697357c0915154ec1e8c4540dc0022b3697357c067d2a6ea1e8c454071c0f8b3697357c00e87a5811f8c4540
  bbox: [-93.8035049, 43.0945892, -93.8032761, 43.0947151]
publishable: false
---

# 99000453 - Stubbins, George E., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **held, HELD (independent re-judge stage 5, mean 3.30)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

1886, 2-storey frame Queen Anne/Stick/Eastlake with Gothic influences; irregular hip roof, oversized two-storey canted bay on a 45-degree axis with smaller rectangular bay, front porch with sawed-work Eastlake detailing, original cedar siding, asphalt roof, stone foundation; corner oriel with bubble/bulls-eye stained glass, decorated vergeboards. SE corner tower removed in 1940s and part of wrap-around porch in late 1930s -- neither modelled. Photos: south side (canted bay, porch), north side, front facing east, back facing west.

## Match decision

Index match retained: `d5fd5e4c` (150.3 m2, OSM+ML, 2.6 m from NRHP point) irregular outline with SE canted-bay point and NE notch matches house+porch north of 1st Ave. SW (City Park across street south, per nomination sketch). **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.58, 0.6, 0.52, 1],
   roof [0.26, 0.24, 0.23, 1], accent [0.18, 0.22, 0.26, 1], texture clapboard. Eave
   7.2 m, total 10.4 m. Candidate was stage 3, HELD (independent judge mean 2.75/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: east and south cross-gables raised with projecting gable walls, stepped vergeboards, arched attic sash and finials; canted bay given a hipped cap, belt course and corner boards; corner oriel with bulls-eye disc and brackets added at NE; Eastlake porch densified (5 turned posts with capitals, spindle rail, 15 sawn brackets, frieze band). Removed SE tower/wrap porch still not modelled.
   Candidate = stage 5, HELD (independent re-judge stage 5, mean 3.30); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- Siding colour not stated (B/W photos) -- muted sage chosen; porch modelled protruding east of outline; exact gable/bay geometry regularised from photos.
